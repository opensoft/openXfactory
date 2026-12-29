from scripts.omnigate_rings.decisions import Engine

from .fixtures import event, replay_cases, reservation, world


def test_reports():
    replay_cases("X04")
    w = world()
    w["reservations"]["j1"] = reservation()
    e = Engine(w)
    e.apply(
        event(
            "terminate",
            retained=4096,
            facts={"terminated": True, "cpu_ms": 300, "peak_memory": 180},
        )
    )
    report = e.apply(event("usage", actor="steward-a"))["view"]
    assert list(report["usage"]) == ["a"]
    assert (
        report["usage"]["a"]["cpu_ms"] == 300
        and report["usage"]["a"]["peak_memory"] == 180
    )
    assert "j1" not in str(report) and "owner" not in str(report)
