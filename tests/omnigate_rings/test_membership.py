from scripts.omnigate_rings.decisions import Engine

from .fixtures import event, replay_cases, world


def test_membership():
    replay_cases("R03", "R04", "R05")
    w = world()
    assert (
        Engine(w).apply(event("join", terms=1))["decision"]["reason"]
        == "invitation_invalid"
    )
    assert (
        Engine(w).apply(event("join", "x", terms=2))["decision"]["reason"]
        == "terms_changed"
    )
