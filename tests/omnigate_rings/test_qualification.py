"""Qualification requires full replay even when CI selects only this module."""

import hashlib
import json
from pathlib import Path

from scripts.omnigate_rings.compare import evaluate

ROOT = Path(__file__).resolve().parents[2]
CANDIDATE = ROOT / "scripts/omnigate_rings"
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
    for name, digest in record["digests"].items():
        assert hashlib.sha256((ROOT / name).read_bytes()).hexdigest() == digest, name
    paths = {
        p.relative_to(ROOT).as_posix()
        for p in CANDIDATE.rglob("*")
        if p.suffix in (".py", ".json") and "cases" not in p.parts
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
