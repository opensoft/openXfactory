from scripts.omnigate_rings.decisions import Engine

from .fixtures import offer, replay_cases, world


def test_binding():
    replay_cases("R06", "R07", "R10")
    for field, value in [("profile", "fleet"), ("rings", []), ("installation", "pc2")]:
        w = world()
        w["devices"]["pc1"]["lease"][field] = value
        assert Engine(w).apply(offer())["decision"]["reason"] == "binding_missing"
    assert (
        Engine(world()).apply(offer(runtime=2))["decision"]["reason"]
        == "qualification_missing"
    )
    assert (
        Engine(world()).apply(offer(affiliated=False))["decision"]["reason"]
        == "authority_revoked"
    )
