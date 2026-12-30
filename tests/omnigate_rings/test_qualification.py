"""Qualification requires full replay even when CI selects only this module."""

import hashlib
import json
import subprocess
from pathlib import Path

from scripts.omnigate_rings.compare import evaluate

ROOT = Path(__file__).resolve().parents[2]
CANDIDATE = "d253f975eff0051904fdbc9b010bcc3cc2af126d"
RECORD = ROOT / "specs/051-omnigate-ring-contracts/evidence/conformance.json"


def test_attested_replay():
    record = json.loads(RECORD.read_bytes())
    assert (
        record["kind"] == "omnigate_conformance"
        and record["schema_version"] == "candidate.1"
    )
    assert record["status"] == "offline_verified"
    manifest = json.dumps(record["digests"], sort_keys=True, separators=(",", ":"))
    assert (
        hashlib.sha256(manifest.encode("utf-8")).hexdigest()
        == record["tested_source_sha256"]
    )
    assert (
        record["totals"]
        == evaluate()
        == {
            "families": 40,
            "variants": 90,
            "steps": 144,
            "readers": 2,
            "differences": 0,
        }
    )
    # The historical attestation belongs to the original source tree.
    # Check those bytes independently of the live replay above.
    def original(*args):
        return subprocess.check_output(["git", "--no-replace-objects", *args], cwd=ROOT)

    for name, digest in record["digests"].items():
        raw = original("show", CANDIDATE + ":" + name)
        assert hashlib.sha256(raw).hexdigest() == digest, name
        if name.endswith(".json"):
            assert (ROOT / name).read_bytes() == raw
    paths = {
        name for name in original(
            "ls-tree", "-r", "--name-only", CANDIDATE, "--", "scripts/omnigate_rings"
        ).decode().splitlines()
        if name.endswith((".py", ".json")) and "/cases/" not in name
    }
    paths.update(
        [
            "scripts/omnigate_rings/data/cases/index.json",
            "tests/omnigate_rings/independent/read.mjs",
            "scripts/validate-omnigate-rings.py",
        ]
    )
    assert paths == set(record["digests"])
    assert set(record["controls"]) == {
        "missing_case",
        "unexpected_result",
        "counter_delta",
        "extra_field",
        "missing_reader",
    }
    assert set(record["legacy"]) == {"worker-enrollment", "identity-brokering"}
    assert all(x == "pass" for x in record["legacy"].values())
