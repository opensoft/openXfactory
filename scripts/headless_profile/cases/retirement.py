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
    require(ready(120), "retirement-proof")
    entry = s.admit("legacy", "/adapter/command")
    s.tick("legacy")
    s.setting(adapter=False)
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
