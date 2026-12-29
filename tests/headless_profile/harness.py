"""Synthetic process controls only. Business verdicts belong to the verifier."""

import contextlib
import json
import os
from pathlib import Path
import select
import signal
import subprocess
import sys
import tempfile
import time

ROOT = Path(__file__).resolve().parent / "fixtures/isolated"
MODELS = ("flat", "nested")
FAULTS = ("none", "duplicate", "replay", "case-duplicate", "skip", "miss-control")


class Process:
    def __init__(self, directory, model, defect, provider):
        self.directory = Path(directory)
        self.model, self.defect, self.provider = model, defect, provider
        self.process = None
        self.worker_channel = None

    @contextlib.contextmanager
    def peer(self):
        peer = Process(self.directory, self.model, self.defect, self.provider)
        try:
            peer.start()
            yield peer
        finally:
            peer.stop()

    def start(self):
        child = self.provider.channel() if self.provider else None
        args = [
            sys.executable,
            "-I",
            "-B",
            str(ROOT / "target.py"),
            self.model,
            self.defect,
            str(child.fileno() if child else -1),
        ]
        try:
            self.process = subprocess.Popen(
                args,
                stdin=subprocess.PIPE,
                stdout=subprocess.PIPE,
                cwd=self.directory,
                env={"PYTHONDONTWRITEBYTECODE": "1"},
                pass_fds=(child.fileno(),) if child else (),
                start_new_session=True,
            )
        finally:
            if child:
                child.close()
        self.pid = self.process.pid

    def call(self, **request):
        p = self.process
        p.stdin.write(json.dumps(request).encode() + b"\n")
        p.stdin.flush()
        deadline = time.monotonic() + 30
        line = bytearray()
        while not line.endswith(b"\n"):
            remaining = deadline - time.monotonic()
            if remaining <= 0 or not select.select([p.stdout], [], [], remaining)[0]:
                raise TimeoutError("target barrier")
            chunk = os.read(p.stdout.fileno(), 65536)
            if not chunk:
                raise RuntimeError("target stopped")
            line.extend(chunk)
            if len(line) > 1048576:
                raise ValueError("oversized result")
        return json.loads(line)

    def stop(self):
        p = self.process
        if p is None:
            return
        try:
            p.stdin.close()
            p.wait(timeout=3)
        finally:
            with contextlib.suppress(ProcessLookupError):
                os.killpg(p.pid, signal.SIGKILL)
            p.wait(timeout=3)
            p.stdout.close()

    def restart(self):
        self.stop()
        self.start()

    def assets(self, restore):
        root = self.directory / "ui"
        if restore:
            root.mkdir(exist_ok=True)
            (root / "index.html").write_text("synthetic client")
        elif root.exists():
            (root / "index.html").unlink()
            root.rmdir()


@contextlib.contextmanager
def target(model, defect="none", provider=None):
    if model not in MODELS or defect not in FAULTS:
        raise ValueError("unapproved fixture")
    with tempfile.TemporaryDirectory(prefix="profile-lane-") as directory:
        app = Process(directory, model, defect, provider)
        try:
            app.start()
            yield app
        finally:
            app.stop()
