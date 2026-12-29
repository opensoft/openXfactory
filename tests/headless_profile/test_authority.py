from scripts.headless_profile.authority import decide, facts, parity
import json
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "scripts/headless_profile/data"
EX = DATA / "examples"


def sample(name):
    return json.loads((EX / (name + ".json")).read_text())


@pytest.mark.parametrize("case_id", [f"A{i:02}" for i in range(5, 13)])
def test_scenario(case_id):
    state = facts()
    if case_id == "A05":
        for path in ["http", "adapter"]:
            result = decide(dict(state, revision=5, transport=path))
            assert result["outcome"] == "stale" and result["record"]["policy"] == 2
            assert "intent" not in result["record"] and not result["allowed"]
    elif case_id == "A06":
        for field in ("grant", "consent", "approval"):
            assert not decide(dict(state, **{field: False}))["allowed"]
        assert decide(dict(state, dispatched=True, sink=False))["outcome"] == "suspend"
    elif case_id == "A07":
        profile = sample("durable")
        assert parity(profile) == 13 * 8

        def divergent(binding, path, scenario, inputs):
            return "deny" if (path == "rpc" and scenario == "permit") else decide(inputs)["outcome"]

        with pytest.raises(ValueError, match="command.*rpc.*permit"):
            parity(profile, divergent)
    elif case_id == "A08":
        for name in ("grant", "consent", "approval"):
            result = decide(dict(state, unavailable=name))
            assert result["outcome"] == "unavailable" and result["record"]["source"] == name
    elif case_id == "A09":
        denied = decide(dict(state, grant=False))
        assert decide(dict(state, terminal=denied["terminal"]))["outcome"] == "terminal"
        assert decide(state)["allowed"]
    elif case_id == "A10":
        result = decide(dict(state, sink=False))
        assert not result["ready"] and not result["allowed"] and result["record"] is None
    elif case_id == "A11":
        for approval in (["another", 3], ["original", 4]):
            before = approval.copy()
            assert decide(dict(state, approval=approval))["outcome"] == "missing-approval"
            assert approval == before
    else:
        for origin in ("worker", "tool", "advisory"):
            refused = decide(dict(state, origin=origin, admitted=False))
            assert not refused["allowed"] and refused["record"]
            assert decide(dict(state, origin=origin))["allowed"] == (origin != "advisory")


def test_missing_and_mismatched_dimensions():
    for key in (
        "target",
        "purpose",
        "subject",
        "client",
        "tenant",
        "actor",
        "installation",
        "stack",
        "layer",
        "job",
        "consent",
    ):
        assert not decide(facts() | {key: False})["allowed"]
        missing = facts()
        del missing[key]
        assert not decide(missing)["allowed"]
