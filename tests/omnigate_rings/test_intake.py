from scripts.omnigate_rings.decisions import Engine

from .fixtures import event, replay_cases, world


def test_intake():
    replay_cases("I01", "I02", "I03", "I04", "P04", "P05", "P06")
    s = world()
    assert (
        Engine(s).apply(event("choose_route", route="managed"))["decision"]["outcome"]
        == "deny"
    )
