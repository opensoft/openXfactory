from scripts.omnigate_rings.budgets import ceilings
from scripts.omnigate_rings.decisions import Engine

from .fixtures import capacity, edit, replay_cases, world


def test_examples_and_invalid_replacements():
    replay_cases("C01", "C02", "C03", "C04", "X03")
    for pct in ("-1", "1.001", "1e2", "100.01", "1.", "+1", "0x1", "101"):
        e = Engine(world())
        assert e.apply(edit([("x", pct, 1)]))["decision"]["reason"] == "invalid_plan"
        assert e.state == world()
    for entries in [[("x", "25", 1), ("x", "5", 1)], [("a", "95", 2), ("x", "6", 1)]]:
        assert (
            Engine(world()).apply(edit(entries))["decision"]["reason"] == "invalid_plan"
        )
    assert (
        Engine(world()).apply(edit(limit=[9000, 5, 5, 1]))["decision"]["reason"]
        == "invalid_plan"
    )
    d = world()["devices"]["pc1"]
    for value in [17, 3333, 10003, 2**53 - 1]:
        d["limit"][0] = value
        f = capacity(safe=d["limit"], policy_limit=d["limit"], quantum=[13, 1, 1, 1])
        assert ceilings(d, f)[1]["a"][0] == (value // 2 // 13) * 13
