from scripts.omnigate_rings.decisions import Engine

from .fixtures import attempt, gates, offer, replay_cases, reservation, world


def test_transfer_gates():
    replay_cases("R11", "R12", "R13")
    for field in [
        "source",
        "tenant",
        "worker",
        "profile",
        "destination",
        "ring",
        "device",
        "attempt",
    ]:
        e = offer()
        e["request"]["payload"]["attempt"][field] = "wrong"
        assert Engine(world()).apply(e)["decision"]["reason"] == "scope_mismatch"
    for typ in ("restricted", "patient", "secret", "private"):
        assert (
            Engine(world()).apply(offer(a=attempt(classification=typ)))["decision"][
                "reason"
            ]
            == "release_denied"
        )
    w = world()
    w["reservations"]["j1"] = reservation()
    eng = Engine(w)
    assert (
        eng.apply(offer("accept_result", gates=gates(attempt())[:-1]))["decision"][
            "reason"
        ]
        == "result_unverified"
    )
    assert eng.apply(offer("accept_result", seq=2))["accepted_results"] == 1
    assert eng.apply(offer("accept_result", seq=3))["accepted_results"] == 0
