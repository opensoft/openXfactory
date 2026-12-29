from scripts.omnigate_rings.decisions import Engine

from .fixtures import event, replay_cases, ring, world


def test_unique_ring():
    replay_cases("R01", "R02")
    e = Engine(world())
    assert e.apply(event("provision", ring=ring("a")))["view"] == {"identity": "a"}
    assert (
        e.apply(event("provision", actor="steward-a", ring=ring("a")))["decision"][
            "reason"
        ]
        == "forbidden"
    )
