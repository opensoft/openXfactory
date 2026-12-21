"""Replay pure decisions against a synthetic admission. No provider is invoked."""

import json
import subprocess
from pathlib import Path

import pytest

from scripts.headless_profile import equivalence as eq
from scripts.headless_profile.authority import decide, facts
from scripts.headless_profile.bindings import discover
from scripts.headless_profile.disclosure import project
from scripts.headless_profile.document import load_pair
from scripts.headless_profile.package import build, digest, verify
from scripts.headless_profile.validation import validate

ROOT = Path(__file__).resolve().parents[2]
EX = ROOT / "scripts/headless_profile/data/examples"
RECORD = ROOT / "specs/050-headless-factory-profile/evidence/offline.md"


def trace(results, profile, inventory):
    paths = {
        r["alias"]: r["operation"]
        for c in inventory["callers"]
        for r in c["requests"]
        if r["operation"] == "command"
    }
    assert paths == {"item": "command", "alias": "command"}
    assert discover(profile, {"command": 3}, {"command"})["actions"] == {"command": 3}
    assert decide(facts())["allowed"]
    key = ("tenant", "one", paths["item"], "item", "k1")
    saved = json.dumps({"key": key[-1], "principal": "one", "target": "alias"})
    binding = dict(handle="op1", correlation="c1", provider="p1", purpose="review")
    journal = {key: binding}
    # Drop the admission response. Only the scoped key survives in the new client.
    fresh = json.loads(saved)
    assert results["tracking-alias-reload"]["decision"] == "retry"
    target = {"alias": "item"}[fresh["target"]]
    replay = ("tenant", fresh["principal"], paths[fresh["target"]], target, fresh["key"])
    recovered = journal.setdefault(replay, {"handle": "duplicate"})
    assert len(journal) == 1 and recovered == binding
    assert results["tracking-purpose"]["reason"] == "conflict"
    assert results["worker-fresh"]["decision"] == "send"
    # The fixture supplies a known acceptance, then rechecks the returning old owner.
    assert results["worker-late-writer"]["decision"] == "stop"
    assert results["worker-before-fence"]["decision"] == "reconcile"
    assert results["worker-inflight"]["decision"] == "suspend"
    assert results["worker-no-sink"]["decision"] == "stop"
    assert results["worker-cleanup"]["decision"] == "reconcile"
    assert results["worker-verified"]["decision"] == "verify"
    assert results["tracking-recovered"]["reason"] == "verified"
    assert results["tracking-revoked"]["decision"] == "refuse"
    assert not decide(dict(facts(), grant=False))["allowed"]
    assert not decide(dict(facts(), sink=False))["allowed"]
    receipts = {recovered["handle"]: {"receipt": recovered["provider"], "private": "hidden"}}
    assert project("evidence", receipts, {"op1": {"receipt"}}) == {"op1": {"receipt": "p1"}}
    assert project("evidence", receipts, {}) == {}
    return digest(eq.canonical([recovered, results]).encode())


def test_lost_response():
    profile, inventory = load_pair(EX / "durable.json", EX / "durable-inventory.json")
    assert validate(profile, inventory) == 104
    all_cases = eq.schedule(5073)
    selected = [
        "tracking-alias-reload",
        "tracking-purpose",
        "worker-fresh",
        "worker-late-writer",
        "worker-before-fence",
        "worker-inflight",
        "worker-no-sink",
        "worker-cleanup",
        "worker-verified",
        "tracking-recovered",
        "tracking-revoked",
    ]
    cases = {k: all_cases[k] for k in selected}
    observations = eq.exercise(cases)
    assert observations.keys() == {"node", "python"}
    for results in observations.values():
        assert results == {k: expected for k, (_, expected) in cases.items()}
    assert trace(observations["python"], profile, inventory) == trace(
        observations["node"], profile, inventory
    )
    assert trace(observations["python"], profile, inventory) in RECORD.read_text()


def test_evidence():
    source = build(ROOT)
    assert verify(ROOT, digest(source), "1.0.0", set()) == source
    record = RECORD.read_text()
    # T023 freezes exactly the 30-file historical inventory. Reconstruct it
    # from the recorded Git tree, independently of subsequent package growth.
    commit = "2ae9e60b781b8596101a45bf93161d4fb57fbc40"
    assert commit in record and "T023" in record
    original = json.loads(source)
    historic = subprocess.check_output(
        [
            "git",
            "ls-tree",
            "-r",
            "--name-only",
            commit,
            "--",
            "scripts/headless_profile",
            "scripts/validate-headless-profile.py",
        ],
        cwd=ROOT,
        text=True,
    ).splitlines()
    original["files"] = [row for row in original["files"] if row["path"] in historic]
    assert [r["path"] for r in original["files"]] == sorted(historic) and len(historic) == 30
    for row in original["files"]:
        row["sha256"] = digest(
            subprocess.check_output(["git", "show", commit + ":" + row["path"]], cwd=ROOT)
        )
    assert digest((eq.canonical(original) + "\n").encode()) in record
    assert all(pin in record for pin in eq.PINS.values())
    assert "evidence/offline.md" in (ROOT / "README.md").read_text()
    for seed in (5073, 755894362):
        historical = eq.schedule(seed)
        expected = {key: value for key, (_, value) in historical.items()}
        assert digest(eq.canonical(expected).encode()) in record
        assert len(historical) == 158
    with pytest.raises(ValueError, match="substitution"):
        verify(ROOT, "0" * 64, "1.0.0", set())
