import pytest

from scripts.headless_profile.disclosure import authenticate, human_decision, project, deliver


def grant(name="alpha"):
    return dict(
        identity=name,
        issuer="issuer",
        approver="reviewer",
        expiry=7,
        audit="record",
        principal="machine",
        client=name,
        current=True,
        session=None,
    )


@pytest.mark.parametrize("case_id", ["A13", "A14", "A15", "A16", "A17"])
def test_scenario(case_id):
    proof = dict(
        principal="human",
        authenticated=True,
        current=True,
        decision="d",
        intent="i",
        role=True,
        fresh=True,
    )
    if case_id == "A13":
        assert human_decision(grant() | {"claimed_actor": "human"}, "d", "i") == "refused"
    elif case_id == "A14":
        rows = {"a": {"public": 1, "private": 2}, "b": {"public": 3}}
        for surface in ("list", "total", "evidence", "cache", "export", "projection"):
            assert project(surface, rows, {"a": {"public"}}) == (
                1 if surface == "total" else {"a": {"public": 1}}
            )
            assert project(surface, rows, {}) == project(surface, {}, {})
        assert project("evidence", rows, {"a": {"public"}}, "b") == project(
            "evidence", rows, {"a": {"public"}}, "missing"
        )
    elif case_id == "A15":
        assert human_decision(proof, "d", "i") == "record"
        for key in ["fresh", "authenticated", "current", "role"]:
            assert human_decision(proof | {key: False}, "d", "i") == "refused"
        for decision, intent in [("other", "i"), ("d", "other")]:
            assert human_decision(proof, decision, intent) == "refused"
    elif case_id == "A16":
        assert not authenticate(grant(), "beta", 1)
        assert authenticate(grant(), "alpha", 1)
        assert not authenticate(grant() | {"session": "borrowed"}, "alpha", 1)
        assert not authenticate(grant(), "alpha", 7)
        for key in ("issuer", "approver", "audit", "current", "identity"):
            assert not authenticate(grant() | {key: None}, "alpha", 1)
        browser = grant() | {"principal": "browser", "session": "alpha"}
        assert not authenticate(browser, "alpha", 1)
        assert authenticate(browser | {"origin": True, "csrf": True}, "alpha", 1)
    else:
        for principal in ("machine", "delegated"):
            assert (
                human_decision(proof | dict(principal=principal, human_present=True), "d", "i")
                == "refused"
            )
        assert human_decision(None, "d", "i") == "blocked"
        assert human_decision(proof, "d", "i") == "record"


def test_parked_delivery():
    packet = dict(
        situation="held",
        evidence="ref",
        options={"one": "stop", "two": "proceed"},
        recommendation="one",
        silence="blocked",
    )
    assert deliver(packet) == "parked"
    for bad in [
        dict(options={}),
        dict(options=dict.fromkeys("abcd", "wait")),
        dict(recommendation="none"),
        dict(silence="go"),
        dict(evidence=None),
    ]:
        with pytest.raises(ValueError):
            deliver(packet | bad)
