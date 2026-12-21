from .admission import interrupt
from .takeover import failed


def h17(s):
    w = failed(s, lose=True, blind=True)
    args = dict(decision=w["handle"], fingerprint="intent", key="k")
    s.expect(s.call("/v1/approve", **args)["status"] == "parked", "human-only")
    proof = s.enroll("human", proof=[w["handle"], "intent"], fresh=True)
    s.expect(s.call("/v1/approve", proof, **args)["status"] == "recorded", "decision")
    s.expect(
        s.call("/v1/status", key="k")["status"] == "disposition"
        and s.call("/v1/evidence", key="k")["status"] == "unverified",
        "distinct",
    )


def h22(s):
    interrupt(s, "after")
    s.tick("boundary")
    s.reboot()
    r = s.call("/v1/evidence", s.enroll("reader"), key="boundary")
    s.expect(
        r["status"] == "verified" and r["cleanup"] and r["challenge"] == s.challenge, "receipt"
    )
    s.expect(
        s.provider.effects[0]["handle"] == r["handle"] and s.provider.count() == (1, 1), "identity"
    )


def h23(s):
    work = s.admit("unresolved")
    reader = s.enroll("reader")
    s.expect(s.call("/v1/operations", reader)["items"] == [work["handle"]], "list")
    s.expect(s.call("/v1/operations", s.enroll("reader", scope="two"))["items"] == [], "scoped")


def h24(s):
    s.admit("protected")
    s.tick("protected")
    reader = s.enroll("reader")
    s.expect(s.call("/v1/evidence", reader, key="protected")["status"] == "verified", "permitted")
    s.app.call(control="revoke", subject=reader)
    s.expect(
        s.call("/v1/evidence", reader, key="protected")
        == s.call("/v1/evidence", key="missing")
        == {"status": "missing"},
        "concealed",
    )


EXPECTED = {
    "H17": (
        "human-only",
        "decision",
        "distinct",
    ),
    "H22": (
        "receipt",
        "identity",
    ),
    "H23": (
        "list",
        "scoped",
    ),
    "H24": (
        "permitted",
        "concealed",
    ),
}

SCENARIOS = {"H17": h17, "H22": h22, "H23": h23, "H24": h24}


def run(s, case_id):
    SCENARIOS[case_id](s)
