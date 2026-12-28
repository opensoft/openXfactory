from unittest.mock import patch

from .fixtures import event, world


def test_no_shared_state_or_live_inputs():
    with (
        patch("builtins.open", side_effect=AssertionError),
        patch("time.time", side_effect=AssertionError),
    ):
        a, b = world(), world()
        assert a == b and a["clock"].endswith("Z") and len(a["offsets"]) >= 2
        a["devices"]["pc1"]["selected"].clear()
        assert b["devices"]["pc1"]["selected"]
        first, second = event("reserve"), event("reserve")
        assert first == second
        first["facts"]["probe"] = True
        assert "probe" not in second["facts"]
        assert len(b["rings"]) == 5 and len(b["devices"]) == 2
