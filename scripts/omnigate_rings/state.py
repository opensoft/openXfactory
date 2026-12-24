"""State shared by the candidate's trusted offline decision handlers."""

from .loader import check


class Refusal(Exception):
    def __init__(self, reason, outcome):
        super().__init__(reason)
        self.reason = reason
        self.outcome = outcome


def refuse(reason, outcome="deny"):
    raise Refusal(reason, outcome)


def current(start, at, expires):
    return start <= at < expires


def record(kind, **fields):
    return check(kind, dict(kind=kind, schema_version="candidate.1", **fields))


def parts(s, e):
    a = e["request"]["scope"]
    return (
        s["devices"][a["device"]],
        a["ring"],
        a["attempt"],
        e["request"]["payload"],
        e["facts"],
    )


def counters(s, device):
    rings = {}
    for item in s["reservations"].values():
        if item["device"] != device:
            continue
        q = rings.setdefault(item["ring"], [0] * 4)
        for i, x in enumerate(item["charge"]):
            q[i] += x
    return [sum(v[i] for v in rings.values()) for i in range(4)], rings
