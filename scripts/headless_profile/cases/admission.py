from ..document import require


def identity(row):
    return row["handle"], row["ref"], row["correlation"]


def interrupt(s, side):
    s.setting(cut=side, disconnect=side == "after")
    try:
        s.admit("boundary")
    except RuntimeError as exc:
        require(
            str(exc) == "target stopped" and s.app.process.wait(timeout=3) == 0, "unexpected-crash"
        )
    else:
        raise ValueError("missing-disconnect")
    s.reboot()


def h06(s):
    interrupt(s, "before")
    s.expect(s.call("/v1/operations")["items"] == [], "rollback")
    interrupt(s, "after")
    original = s.call("/v1/status", key="boundary")
    s.expect(identity(s.admit("boundary")) == identity(original), "identity")
    s.tick("boundary")
    s.expect(s.provider.count() == (1, 1), "once")


def h07(s):
    s.admit("edit", selection="a", revision=2)
    s.expect(s.admit("edit", selection="b", revision=3)["status"] == "conflict", "conflict")
    s.expect(not s.provider.effects, "no-effect")


def h08(s):
    work = s.admit("aliases")
    for path in ["/adapter/command", "/rpc/command", "/v1/command"]:
        require(identity(s.admit("aliases", path)) == identity(work), "alias")
        s.tick("aliases")
    s.expect(s.provider.count() == (1, 1), "one")


def h09(s):
    work = s.admit("purpose", purpose="p")
    s.expect(s.admit("purpose", purpose="q")["status"] == "conflict", "purpose")
    s.expect(identity(s.admit("purpose", purpose="p")) == identity(work), "unchanged")


def h10(s):
    s.admit("expires")
    s.tick("expires")
    s.setting(now=60)
    s.expect(s.admit("expires")["status"] == "expired", "expired")
    s.expect(s.admit("unused")["status"] == "pending" and s.provider.count() == (1, 1), "unused")


def h12(s):
    interrupt(s, "after")
    s.setting(now=80)
    original = s.call("/v1/status", key="boundary")
    s.expect(identity(s.admit("boundary", "/adapter/command")) == identity(original), "reload")
    s.tick("boundary")
    s.setting(now=139)
    s.expect(identity(s.admit("boundary")) == identity(original), "retained")
    s.setting(now=140)
    s.expect(s.admit("boundary")["status"] == "expired" and s.provider.count() == (1, 1), "expired")


EXPECTED = {
    "H06": (
        "rollback",
        "identity",
        "once",
    ),
    "H07": (
        "conflict",
        "no-effect",
    ),
    "H08": ("one",),
    "H09": (
        "purpose",
        "unchanged",
    ),
    "H10": (
        "expired",
        "unused",
    ),
    "H12": (
        "reload",
        "retained",
        "expired",
    ),
}

SCENARIOS = {"H06": h06, "H07": h07, "H08": h08, "H09": h09, "H10": h10, "H12": h12}


def run(s, case_id):
    SCENARIOS[case_id](s)
