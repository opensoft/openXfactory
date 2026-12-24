from scripts.omnigate_rings.decisions import Engine
from scripts.omnigate_rings.state import current, refuse

from .fixtures import event, world


def test_rollback_and_half_open_clock():
    eng = Engine(world())

    def fault(s, e):
        s["devices"].clear()
        refuse("authority_expired")

    eng.handlers = {"approve_plan": fault}
    assert eng.apply(event("approve_plan"))["decision"]["reason"] == "authority_expired"
    assert eng.state == world()
    assert (
        eng.apply(event("approve_plan", rev=0, seq=2))["decision"]["reason"]
        == "stale_revision"
    )
    assert (
        eng.apply(event("approve_install", seq=3))["decision"]["reason"]
        == "unsupported"
    )
    assert not current("2026-01-01T11:00:00Z", world()["clock"], world()["clock"])
