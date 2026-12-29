from ..document import require


def ready(now, events=(), owner=True, known=True, cadence=60):
    if not owner or not known or not cadence:
        return False
    last = max((end for end, kind in events if kind in ("gap", "call", "unknown")), default=0)
    return now - last >= max(60, cadence)


def c10(s):
    s.expect(not ready(59) and ready(60), "window")
    s.expect(not ready(120, owner=False) and not ready(120, known=False), "caller")
    s.expect(not ready(120, cadence=None) and not ready(120, events=[(90, "unknown")]), "cadence")
    s.expect(s.admit("periodic", "/adapter/command")["status"] == "pending", "retained")


def c11(s):
    from .access import inventory

    cadence = max(c["cadence_seconds"] for c in inventory()["callers"])
    s.setting(now=120)
    entry = s.admit("legacy", "/adapter/command")
    require(s.app.call(control="retire", cadence=cadence)["status"] == "blocked", "recent-call")
    s.setting(now=120 + cadence - 1)
    s.app.call(control="gap")
    s.setting(now=120 + cadence)
    require(s.app.call(control="retire", cadence=cadence)["status"] == "blocked", "observation-gap")
    s.setting(now=120 + cadence * 2)
    require(s.app.call(control="retire", cadence=cadence)["status"] == "disabled", "retirement")
    s.expect(s.admit("legacy", "/adapter/command")["status"] == "unknown", "disabled")
    s.setting(adapter=True)
    original = s.admit("legacy", "/adapter/command")
    s.expect(original["handle"] == entry["handle"] and original["ref"] == entry["ref"], "restore")
    s.expect(s.tick("legacy")["status"] == "verified" and s.provider.count() == (1, 1), "one")


def c12(s):
    s.expect(not ready(100, events=[(80, "gap")]), "gap")
    s.expect(ready(140, events=[(80, "gap")]) and not ready(140, events=[(81, "call")]), "restart")


EXPECTED = {
    "C10": (
        "window",
        "caller",
        "cadence",
        "retained",
    ),
    "C11": (
        "disabled",
        "restore",
        "one",
    ),
    "C12": (
        "gap",
        "restart",
    ),
}

SCENARIOS = {"C10": c10, "C11": c11, "C12": c12}


def run(s, case_id):
    SCENARIOS[case_id](s)
