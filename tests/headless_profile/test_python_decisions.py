import hashlib
import json
import subprocess
import sys
from pathlib import Path

import pytest

SOURCE = Path(__file__).resolve().parents[2] / "scripts/headless_profile"
ENGINE = "evaluate.py"


def request(root, name, patch):
    raw = (root / "data" / (name + ".json")).read_bytes()
    table = json.loads(raw)
    suite = json.loads((root / "data" / (name + "-vectors.json")).read_bytes())
    fields = suite["base"] | patch
    return dict(
        table=name,
        edition=1,
        digest=hashlib.sha256(raw).hexdigest(),
        state={k: v for k, v in fields.items() if k not in table["policy"]},
        policy={k: fields[k] for k in table["policy"]},
    )


def run(root, data, status):
    args = [sys.executable, root / ENGINE]
    p = subprocess.run(args, input=data, cwd=root, timeout=30, capture_output=True)
    assert p.returncode == status, (p.stderr, p.stdout)
    if status:
        assert not p.stdout and b"private" not in p.stderr
        return
    return json.loads(p.stdout)


def vectors():
    for table in ("tracking", "worker"):
        doc = json.loads((SOURCE / "data" / (table + "-vectors.json")).read_bytes())
        for vector in doc["cases"]:
            yield pytest.param(table, vector, id=table + "-" + vector["id"])


@pytest.mark.parametrize("name,vector", list(vectors()))
def test_vector(name, vector):
    req = request(SOURCE, name, vector["patch"])
    expected = vector["expected"]
    actual = run(SOURCE, json.dumps(req).encode(), 0 if expected else 2)
    if expected:
        action, reason = expected.split(":")
        delay = req["policy"]["delay"] if action in {"poll", "retry"} else 0
        assert actual == dict(
            table=name,
            edition=1,
            digest=req["digest"],
            decision=action,
            reason=reason,
            delay=delay,
            effects=vector["effects"],
        )


def test_malformed_inputs():
    req = request(SOURCE, "worker", {})
    for bad in [
        dict(edition=True),
        dict(digest="0" * 64),
        dict(table="../tracking"),
        dict(extra="private"),
        dict(state={}),
        dict(policy={}),
    ]:
        run(SOURCE, json.dumps(req | bad).encode(), 2)
    raw = json.dumps(req).encode()
    # Escaping the first occurrence cannot bypass duplicate-member detection.
    run(SOURCE, b'{"ed\\u0069tion":1,' + raw[1:], 2)
    for data in [
        b'{"edition":1,' + raw[1:],
        raw.replace(b'"edition": 1', b'"edition": 1.0'),
        raw + b"{}",
        raw.replace(b'"current": 3', b'"current": -0'),
        b"\xff",
    ]:
        run(SOURCE, data, 2)


@pytest.mark.parametrize("fault", ["cycle", "overlap", "missing", "outcome", "operator"])
def test_invalid_table(tmp_path, fault, monkeypatch):
    from scripts.headless_profile.evaluate import export

    monkeypatch.chdir(tmp_path)
    export("worker")
    tmp_path = tmp_path / "offline-worker"
    req = request(SOURCE, "worker", {})
    path = "data/worker.json"
    table = json.loads((SOURCE / path).read_bytes())
    nodes = table["nodes"]
    if fault == "cycle":
        nodes["grant"][3] = "access"
    elif fault == "overlap":
        nodes["extra"] = nodes["grant"]
    elif fault == "missing":
        nodes["access"].pop()
    elif fault == "outcome":
        nodes["grant"][4] = "invalid:outcome"
    else:
        nodes["grant"][1] = "unsupported"
    raw = json.dumps(table).encode()
    (tmp_path / path).write_bytes(raw)
    req["digest"] = hashlib.sha256(raw).hexdigest()
    run(tmp_path, json.dumps(req).encode(), 1)
