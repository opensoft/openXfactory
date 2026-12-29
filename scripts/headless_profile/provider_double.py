"""Job-owned observer. The only transport is a private inherited socket pair."""

import json
import socket
import threading


if __package__ == "headless_profile":
    from factory_components import load
else:
    from ..factory_components import load

load("openxmuscle")
from openxmuscle.provider_double import Observer as WorkerObserver


class Observer(WorkerObserver):
    def __init__(self):
        super().__init__()
        self.connections = []
        self.errors = []
        self.closed = False
        self.stalls = {}

    def __enter__(self):
        return self

    def channel(self):
        server, child = socket.socketpair()
        thread = threading.Thread(target=self._listen, args=(server,), daemon=True)
        self.connections.append((server, thread))
        thread.start()
        return child

    def stall(self, ref):
        self.stalls[ref] = (threading.Event(), threading.Event())
        return self.stalls[ref]

    def _listen(self, server):
        try:
            with server, server.makefile("rb") as stream:
                for raw in stream:
                    request = json.loads(raw)
                    result = self.handle(request)
                    if request["op"] == "send" and request["ref"] in self.stalls:
                        arrived, release = self.stalls[request["ref"]]
                        arrived.set()
                        if not release.wait(35):
                            raise TimeoutError("provider not released")
                    server.sendall(json.dumps(result).encode() + b"\n")
        except Exception as exc:
            self.errors.append(type(exc).__name__)

    def __exit__(self, *_):
        for server, thread in self.connections:
            thread.join(1)
            if thread.is_alive():
                self.errors.append("residual-provider-channel")
                server.close()
        self.closed = True
        if self.errors:
            raise RuntimeError("provider cleanup or protocol failed")
