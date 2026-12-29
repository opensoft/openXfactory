import json
from pathlib import Path

import pytest

EVIDENCE = (
    Path(__file__).resolve().parents[2] / "specs/051-omnigate-ring-contracts/evidence"
)


def review(doc):
    decisions = json.loads(doc.split("```json\n", 1)[1].split("```", 1)[0])
    assert (
        decisions["kind"] == "adoption_status"
        and decisions["schema_version"] == "candidate.1"
    )
    assert set(decisions["owners"]) == {
        "identity",
        "installer",
        "managed_delivery",
        "broker",
        "worker",
        "dispatch",
        "domain",
    }
    assert decisions["evidence"] == "offline_only"
    assert set(decisions["owners"].values()) == {"deferred"}
    assert (
        decisions["personal_pilot"]
        == decisions["managed_pilot"]
        == decisions["release"]
        == "deferred"
    )
    for term in [
        "signed update",
        "restart",
        "harmless",
        "concurrent",
        "withdrawal",
        "restore",
        "rollback",
        "successor",
        "digests",
    ]:
        assert term in doc.lower()


def test_handoff():
    text = (EVIDENCE / "handoff.md").read_text()
    review(text)
    for k in ("release", "personal_pilot", "managed_pilot", "broker", "domain"):
        with pytest.raises(AssertionError):
            review(text.replace('"' + k + '": "deferred"', '"' + k + '": "ready"'))
