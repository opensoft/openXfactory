from scripts.omnigate_rings.decisions import Engine

from .fixtures import event, replay_cases, world


def test_public():
    replay_cases("P01", "P02", "P03")
    eng = Engine(world())
    assert all(
        r["instance"] is None for r in eng.apply(event("discover"))["view"]["directory"]
    )
    assert (
        eng.apply(event("link", subject="other", facts={"proof": True}))["decision"][
            "reason"
        ]
        == "unverified"
    )
