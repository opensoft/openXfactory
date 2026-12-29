from scripts.omnigate_rings.decisions import Engine

from .fixtures import event, offer, replay_cases, world


def test_evidence_and_single_release():
    replay_cases("C07")
    e = Engine(world())
    assert e.apply(offer("reserve"))["decision"]["work_grants"] == 1
    assert e.apply(offer("deliver", seq=2))["bytes_released"] == 8
    assert e.apply(offer("deliver", seq=2))["bytes_released"] == 0
    assert (
        e.apply(event("reclaim", seq=3, facts={"reclaimed": True}))["device"][-1] == 1
    )
    assert e.apply(
        event("terminate", seq=4, facts={"terminated": True}, retained=4096)
    )["device"] == [0, 0, 4096, 0]
    assert (
        e.apply(event("reclaim", seq=5, facts={"reclaimed": True}))["device"] == [0] * 4
    )
    assert e.apply(offer("reserve", seq=6))["decision"]["outcome"] != "allow"
