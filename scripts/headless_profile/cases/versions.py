"""Synthetic immutable tuple catalog and reversible switch tests."""

from ..document import require

PARTS = ("client", "api", "worker", "ingress", "queue", "store")


# Independently frozen release inventory for the synthetic split.
CATALOG = {
    "client-0": "ee7134051be22166e2b7fcf7778ba15a209fc977f5aa6aab429cf4e60f251a28",
    "client-1": "8a383da2800116eef8af4c705f422ef5b40cddd550a4aec514c6d73b6c9d9155",
    "client-2": "9e185994326afcb034b588da1573e23fca08380ca8133a8be24855b9bdc69504",
    "api-0": "59609ebd8674a7ab9f71054af61a84a23dbc0da64b1f9fa37c30756ab1cc8d87",
    "api-1": "76af9c1debb3d1d294a5d9399021bf620f2cc45e55485981032ac1785fa0e177",
    "api-2": "5e71403dfa4b822f502561e6d593460393cb6092a59fa8e3f9119b7fb896708b",
    "worker-0": "1ea44109abe15d037cbed0be3579081ed21e12956020aa0250f9baaf9629f38f",
    "worker-1": "aa4e4d6afe654a90436ae5792b7d97b120546c08637289f7fb72ab1edd2fcb48",
    "worker-2": "ad488633604304d6e7caf490078862d524fedc53dc7c05ecef0554624132aed9",
    "ingress-0": "0a26ac6c583ce36f6d7f6f4d370dbdeb25e34d952a6ef26b1e71e52231a8ff33",
    "ingress-1": "969bd195c9dd95004704f71dd6e9af68eeedb6af95426ece14a0b553e253ac36",
    "ingress-2": "f41e85a5aca3074f28a3a2f3e04f0d5a5a2517fcd1c4aa1cbe0d9380874eb054",
    "queue-0": "cf17b5ce3287d1e513de57968b41586a6d25da9ace6775cdfa57b09ffa26028c",
    "queue-1": "d1a3ff87157f717dcec3944edcd7212849084d8b5c8304609d97e9ff623b6a5a",
    "queue-2": "3f87e88e4f766f22446cafaf294889b5c2e2c888c154ad1f1b75486505df8867",
    "store-0": "0d4a5dad32754647224cb91a3d7c2852b6f7b14e3f34befd50045dc38e781408",
    "store-1": "4ec98b83891cdbca69eba9f2ace9f613133eee1209226dcb7ccc5a53a8f0e714",
    "store-2": "bdbcc978b699a46eb821366e60531ae725522db9111e7e810d71c74595af1fb9",
}


def digest(part, version):
    return CATALOG.get(part + "-" + version)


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
    result = s.app.call(control="switch", component=part, version=version)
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
    refused = s.app.call(control="switch", component="worker", version="0")
    require(refused["status"] == "unreadable", "predecessor-reader")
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
