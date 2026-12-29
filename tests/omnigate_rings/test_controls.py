from scripts.omnigate_rings.decisions import Engine

from .fixtures import event, offer, replay_cases, reservation, world


def test_exit_scopes_and_drain():
    replay_cases("R08", "R09", "C08")
    for action in ["stop", "disable", "leave", "withdraw", "suspend"]:
        w = world()
        w["reservations"]["j1"] = reservation()
        e = Engine(w)
        assert e.apply(event(action))["decision"]["outcome"] == "allow"
        assert e.apply(offer("accept_result", seq=2, rev=2))["accepted_results"] == 0
        assert e.state["devices"]["pc2"] == w["devices"]["pc2"]
    w = world()
    w["reservations"]["j1"] = reservation()
    e = Engine(w)
    e.apply(event("pause", until="2026-01-01T12:01:00Z"))
    assert (
        e.apply(offer("accept_result", seq=2, rev=2, at="2026-01-01T12:01:00Z"))[
            "accepted_results"
        ]
        == 0
    )
    assert (
        e.apply(event("resume", seq=3, rev=2, at="2026-01-01T12:02:00Z"))["decision"][
            "outcome"
        ]
        == "deny"
    )
