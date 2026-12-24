from scripts.omnigate_rings.decisions import Engine

from .fixtures import edit, event, offer, replay_cases, reservation, world


def test_reconnect():
    replay_cases("P09", "C09", "C10")
    w = world()
    w["reservations"]["j1"] = reservation()
    e = Engine(w)
    e.apply(edit([("a", "1", 1), ("x", "25", 1), ("y", "12.5", 1), ("z", "12.5", 1)]))
    assert (
        e.apply(offer("reserve", job="other", rev=2, seq=2))["decision"]["outcome"]
        != "allow"
    )
    assert (
        e.apply(offer("reserve", r="x", job="x", rev=2, seq=3))["decision"]["outcome"]
        == "allow"
    )
    assert (
        e.apply(
            event("reconcile", seq=4, rev=2, facts={"online": True, "confirmed": True})
        )["decision"]["reason"]
        == "cleanup_pending"
    )
    assert e.state["devices"]["pc1"]["applied"] == 1
