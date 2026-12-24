from .availability import available
from .selections import selected
from .state import parts, refuse


def gates(d, r, item, e):
    e["request"]["operation"]
    q = e["request"]["scope"]
    p = e["request"]["payload"]["attempt"]
    f = e["facts"]
    lease = d["lease"]
    if (
        not item
        or p != f.get("origin")
        or (
            p["device"],
            p["attempt"],
            p["ring"],
            p["profile"],
            p["source"],
            p["tenant"],
            p["worker"],
            p["destination"],
        )
        != (
            d["id"],
            q["attempt"],
            r,
            q["profile"],
            item["source"],
            item["instance"],
            lease["worker"],
            "result-" + r,
        )
    ):
        refuse("scope_mismatch")
    if p["expires"] <= e["at"]:
        refuse("authority_expired")
    return p


def policy(s, e):
    d, r, job, _p, f = parts(s, e)
    item = s["rings"].get(r)
    a = gates(d, r, item, e)
    selected(s, e)
    ctl = d["controls"].get(r)
    if ctl:
        if ctl["action"] == "reduce":
            refuse("reconcile_pending", "wait")
        if ctl["action"] != "pause" or e["request"]["operation"] != "accept_result":
            refuse("unavailable", "wait")
        if ctl["until"] <= e["at"]:
            refuse("authority_expired")
    if a["classification"] in ("patient", "secret", "restricted") or (
        a["classification"] == "private"
        and (item["mode"] != "private" or d["tier"] != "managed")
    ):
        refuse("release_denied")
    op = e["request"]["operation"]
    stages = [
        ("release", item["source"], "release_denied"),
        ("isolation", "host", "isolation_unproven"),
    ]
    if op == "accept_result":
        stages.append(("result", "domain", "result_unverified"))
    for stage, issuer, reason in stages:
        proof = [g for g in f.get("gates", []) if g["stage"] == stage]
        if (
            len(proof) != 1
            or proof[0]["issuer"] != issuer
            or not proof[0]["passed"]
            or proof[0]["expires"] <= e["at"]
            or proof[0]["attempt"] != job
        ):
            refuse(reason)
    if not f.get("enforced"):
        refuse("limit_unsupported")
    return a


def transfer(s, e):
    d, r, job, _p, _f = parts(s, e)
    a = policy(s, e)
    op = e["request"]["operation"]
    available(s, e, a)
    if op == "dispatch":
        return "dispatched", {}
    hold = s["reservations"].get(job)
    if (
        not hold
        or hold["attempt"] != a
        or hold["device"] != d["id"]
        or hold["ring"] != r
    ):
        refuse("scope_mismatch")
    if hold["cancelled"] or hold["until"] <= e["at"]:
        refuse("authority_revoked")
    if op == "deliver":
        if hold["status"] != "reserved":
            refuse("scope_mismatch")
        hold["status"] = "running"
        return "delivered", {}
    if hold["status"] != "running" or job in s.setdefault("accepted", []):
        refuse("result_unverified")
    s["accepted"].append(job)
    return "accepted", {}


OPS = dict.fromkeys(["dispatch", "deliver", "accept_result"], transfer)
