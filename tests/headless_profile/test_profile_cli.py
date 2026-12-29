import subprocess
import sys

import json
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "scripts/headless_profile/data"
EX = DATA / "examples"


def sample(name):
    return json.loads((EX / (name + ".json")).read_text())


def invoke(path, inventory=EX / "durable-inventory.json"):
    p = subprocess.run(
        [
            sys.executable,
            ROOT / "scripts/validate-headless-profile.py",
            "--json",
            "--declaration",
            path,
            "--inventory",
            inventory,
        ],
        cwd=path.parent,
        capture_output=True,
        text=True,
        timeout=10,
    )
    assert "private-value" not in p.stdout + p.stderr
    return p.returncode, json.loads(p.stdout)


def test_cli(tmp_path):
    p = tmp_path / "private-value"
    assert invoke(p)[0] == 2
    for name in ["durable", "read-only"]:
        assert invoke(EX / (name + ".json"), EX / (name + "-inventory.json")) == (
            0,
            {"status": "pass", "scope": "offline"},
        )
    for text in ['{"schema_version":1,"schema_version":1}', "NaN", '{"private-value":1}', "["]:
        p.write_text(text)
        assert invoke(p)[0] == 1
    for bad in [
        dict(extra="private-value"),
        dict(extensions=[dict(name="detail", version=1, type="reference", value=1)]),
    ]:
        p.write_text(json.dumps(sample("durable") | bad))
        assert invoke(p)[0] == 1


def test_parse_exact():
    from scripts.headless_profile.document import parse

    for payload in [
        b'{"a": {"b": 1, "b": 2}}',
        b"1.5",
        b"1e6",
        b"Infinity",
        b'{"k":"v"}garbage',
        b"\xff",
        b"2147483648",
    ]:
        with pytest.raises(ValueError):
            parse(payload)
