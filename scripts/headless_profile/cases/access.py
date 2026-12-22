"""Exercise every declared path from independent synthetic principals."""

from ..document import DATA, parse, require


def profile():
    return parse((DATA / "examples/durable.json").read_bytes())


def inventory():
    return parse((DATA / "examples/durable-inventory.json").read_bytes())


def authority_matrix(s):
    expected = parse((DATA / "authority.json").read_bytes())["paths"]
    verified = s.admit("matrix-read")
    s.tick("matrix-read")
    rows = []
    for caller in inventory()["callers"]:
        for r in caller["requests"]:
            for case in expected[r["transport"]]:
                key = (caller["name"], r["path"], case["case"])
                token = s.enroll(
                    "job" if r["transport"] == "schedule" else "client", **case["changes"]
                )
                key_arg = (
                    "matrix-read" if r["operation"] in ("status", "evidence") else "|".join(key)
                )
                before = s.provider.count()
                result = s.call(r["path"], token, key=key_arg)
                audit = s.app.call(control="audit", correlation=s.correlation)
                require(audit.get("outcome") == case["expected"], "decision " + " ".join(key))
                require(
                    set(audit) == {"correlation", "policy", "resource", "actor", "outcome"},
                    "redaction",
                )
                if case["expected"] != "permit":
                    public = (
                        "missing"
                        if r["operation"] == "evidence" and case["expected"] == "revoked"
                        else case["expected"]
                    )
                    require(result["status"] == public, "divergent-refusal")
                    require(s.provider.count() == before, "refused-effect")
                else:
                    positive = {
                        "status": "verified",
                        "evidence": "verified",
                        "command": "pending",
                    }.get(r["operation"], "ok")
                    require(result["status"] == positive, "divergent-permit " + r["path"])
                    if positive == "verified":
                        require(
                            result["handle"] == verified["handle"] and result["cleanup"], "receipt"
                        )
                rows.append(key)
    return rows


def a01(s):
    result = s.call("/v1/discover")
    s.expect(result["versions"] == ["1.0.0"] and result["revision"] == 3, "version")
    s.expect(s.call("/v1/unknown")["status"] == "unknown", "unknown")
    s.expect(
        s.admit("scope", token=s.enroll(actor=False))["status"] == "deny"
        and s.provider.count() == (0, 0),
        "deny",
    )


def a02(s):
    s.setting(source=False)
    s.expect(s.call("/v1/list")["status"] == "unavailable", "outage")
    s.setting(source=True)
    s.expect(s.call("/v1/list", subject="none")["items"] == [], "empty")


def a03(s):
    observed = set(s.call("/v1/discover")["paths"])
    s.expect(
        observed == {r["path"] for c in inventory()["callers"] for r in c["requests"]},
        "shipped-routes",
    )
    s.expect(s.call("/v1/list", s.enroll("reader"))["total"] == 1, "independent")


def a04(s):
    from ..bindings import translate

    mapping = profile()
    s.expect(translate(mapping, "local-conflict") == "conflict", "conflict")
    mapping["outcomes"][2]["code"] = "alternate"
    s.expect(translate(mapping, "alternate") == "conflict", "translation")


def a05(s):
    for path in ["/v1/command", "/adapter/command"]:
        result = s.admit(path, path, s.enroll(revision=4))
        require(result["status"] == "stale" and result["audit"]["outcome"] == "stale", "stale")
    s.expect(s.provider.count() == (0, 0), "no-change")


def a06(s):
    s.admit("pending")
    s.app.call(control="revoke", subject=s.token)
    s.expect(s.tick("pending")["status"] == "blocked" and s.provider.count() == (0, 0), "renew")


def a07(s):
    rows = authority_matrix(s)
    s.expect(len(rows) == 104 and len(set(rows)) == 104, "matrix")
    s.expect(s.provider.count() == (1, 1), "refused-effects")


def a08(s):
    s.setting(source=False)
    r = s.admit("deny")
    s.expect(
        r["status"] == "unavailable"
        and r["audit"]["outcome"] == "unavailable"
        and not s.provider.effects,
        "unavailable",
    )


def a09(s):
    r = s.admit("terminal", token=s.enroll(grant=False))
    s.expect(r["status"] == "revoked" and s.admit("terminal")["status"] == "terminal", "terminal")
    s.expect(s.admit("fresh")["status"] == "pending", "new")


def a10(s):
    s.setting(sink=False)
    s.expect(s.admit("nosink")["status"] == "unavailable" and not s.provider.effects, "sink")
    s.expect(not s.call("/v1/eligibility", readiness=True)["ready"], "readiness")


def a11(s):
    s.expect(
        s.admit("mutated", token=s.enroll(intent="other"))["status"] == "missing-approval", "intent"
    )
    s.expect(
        s.admit("old", token=s.enroll(approval=["original", 2]))["status"] == "missing-approval",
        "revision",
    )


def a12(s):
    s.expect(
        s.admit("raw", token=s.enroll("worker", admitted=False))["status"] == "deny", "admission"
    )
    s.expect(s.admit("advisory", token=s.enroll(origin="advisory"))["status"] == "deny", "advisory")
    s.expect(s.admit("governed", token=s.enroll("worker"))["status"] == "pending", "governed")


def a13(s):
    s.expect(
        s.call("/v1/approve", decision="d", fingerprint="i", claimed="human")["status"] == "parked",
        "spoof",
    )


def a14(s):
    for surface in ("cache", "total", "export", "list", "projection"):
        r = s.call("/v1/list", surface=surface)
        require(r["total"] == 1 and len(r["items"]) == 1, "visible")
        require(
            s.call("/v1/list", surface=surface, subject="hidden")["items"]
            == s.call("/v1/list", surface=surface, subject="missing")["items"]
            == [],
            "filtered",
        )
        token = s.enroll("reader")
        s.app.call(control="revoke", subject=token)
        require(s.call("/v1/list", token, surface=surface)["status"] == "revoked", "revocation")
    s.expect(not s.provider.effects, "before-disclosure")


def a15(s):
    proof = s.enroll("human", proof=["d", "i"], fresh=True)
    s.expect(
        s.call("/v1/approve", proof, decision="d", fingerprint="i")["status"] == "recorded",
        "replacement",
    )
    s.expect(
        s.call("/v1/approve", proof, decision="d", fingerprint="i")["status"] == "parked", "fresh"
    )


def a16(s):
    s.expect(s.call("/v1/list", client="job")["status"] == "deny", "borrowed")
    s.expect(s.call("/v1/list", client="client")["status"] == "ok", "original")
    s.expect(s.call("/v1/list", browser=True)["status"] == "deny", "csrf")


def a17(s):
    for kind in ("client", "delegated"):
        token = s.enroll(kind, proof=["d", "i"], fresh=True)
        require(
            s.call("/v1/approve", token, decision="d", fingerprint="i", human_present=True)[
                "status"
            ]
            == "parked",
            "machine",
        )
    s.expect(
        s.call(
            "/v1/approve",
            s.enroll("human", proof=["d", "other"], fresh=True),
            decision="d",
            fingerprint="i",
        )["status"]
        == "parked",
        "bound",
    )


EXPECTED = {
    "A01": (
        "version",
        "unknown",
        "deny",
    ),
    "A02": (
        "outage",
        "empty",
    ),
    "A03": (
        "shipped-routes",
        "independent",
    ),
    "A04": (
        "conflict",
        "translation",
    ),
    "A05": ("no-change",),
    "A06": ("renew",),
    "A07": (
        "matrix",
        "refused-effects",
    ),
    "A08": ("unavailable",),
    "A09": (
        "terminal",
        "new",
    ),
    "A10": (
        "sink",
        "readiness",
    ),
    "A11": (
        "intent",
        "revision",
    ),
    "A12": (
        "admission",
        "advisory",
        "governed",
    ),
    "A13": ("spoof",),
    "A14": ("before-disclosure",),
    "A15": (
        "replacement",
        "fresh",
    ),
    "A16": (
        "borrowed",
        "original",
        "csrf",
    ),
    "A17": ("bound",),
}

SCENARIOS = {
    "A01": a01,
    "A02": a02,
    "A03": a03,
    "A04": a04,
    "A05": a05,
    "A06": a06,
    "A07": a07,
    "A08": a08,
    "A09": a09,
    "A10": a10,
    "A11": a11,
    "A12": a12,
    "A13": a13,
    "A14": a14,
    "A15": a15,
    "A16": a16,
    "A17": a17,
}


def run(s, case_id):
    SCENARIOS[case_id](s)
