from scripts.omnigate_rings.decisions import Engine

from .fixtures import event, replay_cases, world


def test_qualification():
    replay_cases("P07", "P08")
    assert (
        Engine(world()).apply(event("qualify"))["decision"]["reason"]
        == "qualification_missing"
    )
