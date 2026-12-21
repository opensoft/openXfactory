"""Synthetic immutable tuple catalog and reversible switch tests."""

import hashlib
from ..document import require

PARTS = ("client", "api", "worker", "ingress", "queue", "store")


def digest(part, version):
    return hashlib.sha256((part + "-fixture-" + version).encode()).hexdigest()


def eligible(part, version, identity, withdrawn=()):
    return (
        part in PARTS
        and version in ("0", "1", "2")
        and identity == digest(part, version)
        and identity not in withdrawn
    )


def switch(s, part, version, current):
    identity = digest(part, version)
    require(eligible(part, version, identity), "incompatible")
    result = s.app.call(control="switch", component=part, version=version, digest=identity)
    require(result["components"] == current | {part: identity}, "tuple-drift")
    return identity


def predecessor(part, identity):
    return eligible(part, "1", identity)


def reversible(scope, request):
    return scope == "fixture" or (
        scope == "managed" and request == {"owner": "manager", "accepted": True}
    )


def first(history, withdrawal, pending):
    return history == [] and withdrawal and pending


def c03(s):
    work = s.admit("pending")
    pid = s.app.pid
    for restore in (True, False, True):
        s.app.assets(restore)
        require(s.call("/v1/status", key="pending")["handle"] == work["handle"], "saved-link")
    s.tick("pending")
    s.expect(s.app.pid == pid and s.provider.count() == (1, 1), "unchanged")
    s.expect(
        s.call("/v1/evidence", s.enroll("reader"), key="pending")["ref"] == work["ref"], "saved"
    )


def c04(s):
    current = {}
    for part in PARTS:
        current[part] = switch(s, part, "1", current)
    for part in PARTS:
        key = "switch-" + part
        work = s.admit(key)
        for version in ("2", "1"):
            current[part] = switch(s, part, version, current)
            require(s.call("/v1/status", key=key)["handle"] == work["handle"], "read")
            require(s.call("/v1/list", s.enroll(actor=False))["status"] == "deny", "scope")
        require(s.tick(key)["ref"] == work["ref"], "pending")
    s.expect(s.provider.count() == (6, 6), "tuples")
    s.expect(
        not eligible("queue", "3", "unknown") and not eligible("store", "2", "substitution"),
        "unknown",
    )


def c05(s):
    s.expect(not predecessor("api", None), "missing")
    s.expect(not predecessor("worker", "rebuilt"), "rebuilt")
    s.expect(predecessor("api", digest("api", "1")), "frozen")


def c06(s):
    switch(s, "worker", "2", {})
    w = s.admit("new")
    switch(s, "worker", "1", {})
    s.expect(w["version"] == "2" and s.tick("new")["ref"] == w["ref"], "writer")
    s.expect(not eligible("queue", "3", digest("queue", "3")), "format")


def c07(s):
    s.expect(not reversible("managed", None), "managed")
    s.expect(reversible("managed", {"owner": "manager", "accepted": True}), "handoff")


def c08(s):
    s.expect(first([], True, True), "first")
    s.expect(not first(None, True, True) and not first(["prior"], True, True), "history")
    s.expect(not first([], False, True) and not first([], True, False), "withdrawal")


def c09(s):
    withdrawn = {digest("worker", "1")}
    s.expect(not eligible("worker", "1", digest("worker", "1"), withdrawn), "withdrawn")
    s.expect(eligible("worker", "0", digest("worker", "0"), withdrawn), "alternative")
    s.expect(
        not eligible("worker", "0", digest("worker", "0"), withdrawn | {digest("worker", "0")}),
        "blocked",
    )


EXPECTED = {
    "C03": (
        "unchanged",
        "saved",
    ),
    "C04": (
        "tuples",
        "unknown",
    ),
    "C05": (
        "missing",
        "rebuilt",
        "frozen",
    ),
    "C06": (
        "writer",
        "format",
    ),
    "C07": (
        "managed",
        "handoff",
    ),
    "C08": (
        "first",
        "history",
        "withdrawal",
    ),
    "C09": (
        "withdrawn",
        "alternative",
        "blocked",
    ),
}

SCENARIOS = {"C03": c03, "C04": c04, "C05": c05, "C06": c06, "C07": c07, "C08": c08, "C09": c09}


def run(s, case_id):
    SCENARIOS[case_id](s)
