from scripts.omnigate_rings.decisions import Engine

from .fixtures import NOW, offer, replay_cases, world


def test_availability_and_repeated_hour():
    replay_cases("C06")
    for change in [
        {"zone": "other"},
        {"idle": False},
        {"battery": True},
        {"enforced": False},
        {"safe": [0, 0, 0, 0]},
    ]:
        assert (
            Engine(world()).apply(offer("reserve", **change))["decision"]["outcome"]
            != "allow"
        )
    w = world()
    w["offsets"] = [[NOW, 0], ["2026-01-01T12:30:00Z", -30]]
    w["devices"]["pc1"].update(window=[720, 730], zone="Synthetic/Repeat")
    for at in (NOW, "2026-01-01T12:30:00Z"):
        assert (
            Engine(w).apply(offer("reserve", at=at, zone="Synthetic/Repeat"))[
                "decision"
            ]["reason"]
            == "reserved"
        )
    assert (
        Engine(w).apply(
            offer("reserve", at="2026-01-01T12:10:00Z", zone="Synthetic/Repeat")
        )["decision"]["reason"]
        == "unavailable"
    )
