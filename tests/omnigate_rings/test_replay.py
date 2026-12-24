from scripts.omnigate_rings.decisions import Engine

from .fixtures import event, world


def test_no_disclosure_or_second_effect():
    eng = Engine(world())
    first = event("approve_plan")

    def go(s, e):
        s["devices"]["pc1"]["revision"] += 1
        return "previewed", {}

    eng.handlers = {"approve_plan": go}
    a = eng.apply(first)
    assert a["decision"]["outcome"] == "allow"
    assert eng.apply(first)["replayed"] and eng.state["devices"]["pc1"]["revision"] == 2
    assert (
        eng.apply(event("approve_plan", d="pc2"))["decision"]["reason"]
        == "request_conflict"
    )
    hidden = eng.apply(event("approve_plan", actor="other"))["decision"]
    assert hidden["reason"] == "forbidden" and hidden["revision"] is None
    assert "payload" not in eng.receipts["op-1"]
