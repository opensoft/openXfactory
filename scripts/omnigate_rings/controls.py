"""Persistent owner restrictions are independent of host acknowledgement."""

from .selections import selected
from .state import parts, record, refuse


def cancel(s, d, rings, op, now):
    for job, item in s["reservations"].items():
        if item["device"] == d["id"] and (item["ring"] in rings or op == "withdraw"):
            item["cancelled"] = True
            if job not in d["pending"]:
                d["pending"].append(job)
    if not d["online"] and "host" not in d["pending"]:
        d["pending"].append("host")
    for r in rings:
        if op != "stop":
            d["selected"].pop(r, None)
            d["qualified"].pop(r, None)
            d["controls"].pop(r, None)
        else:
            d["controls"][r] = record("control", action=op, until=now)


def control(s, e):
    r = e["request"]["scope"]["ring"]
    op = e["request"]["operation"]
    now = e["at"]
    if op in ("leave", "suspend"):
        m = s["memberships"].get(r)
        if not m:
            refuse("authority_revoked")
        m["status"] = "left" if op == "leave" else "suspended"
        for other in s["devices"].values():
            if r in other["selected"] and other["person"] == m["person"]:
                cancel(s, other, [r], op, now)
                other["revision"] += 1
        return ("left" if op == "leave" else "suspended"), {}
    d, r, _job, p, f = parts(s, e)
    if op == "withdraw":
        cancel(s, d, list(d["selected"]), op, now)
        d.update(work=False, consent=None, state="withdrawn")
    elif op in ("stop", "disable"):
        if r not in d["selected"]:
            refuse("selection_missing")
        cancel(
            s, d, list(d["selected"]) if op == "stop" and p.get("all") else [r], op, now
        )
    elif op == "pause":
        if r not in d["selected"] or p.get("until", "") <= now:
            refuse("invalid_plan")
        rings = list(d["selected"]) if p.get("all") else [r]
        for k in rings:
            if k in d["controls"]:
                refuse("authority_revoked")
            d["controls"][k] = record("control", action=op, until=p["until"])
            for item in s["reservations"].values():
                if item["device"] == d["id"] and item["ring"] == k:
                    item["until"] = min(item["until"], p["until"])
    else:
        if (
            not d["online"]
            or d["pending"]
            or not f.get("approved")
            or not f.get("confirmed")
        ):
            refuse("authority_revoked")
        for k in list(d["selected"]) if p.get("all") else [r]:
            if d["controls"].get(k, {}).get("action") not in ("pause", "stop"):
                refuse("authority_revoked")
            selected(
                s,
                dict(
                    e,
                    request=dict(
                        e["request"], scope=dict(e["request"]["scope"], ring=k)
                    ),
                ),
            )
            del d["controls"][k]
    d["revision"] += 1
    return {
        "pause": "draining",
        "stop": "stopped",
        "disable": "disabled",
        "resume": "resumed",
        "withdraw": "withdrawn",
    }[op], {}


def reconcile(s, e):
    d, _r, _, _, f = parts(s, e)
    if not f.get("online") or not f.get("confirmed"):
        refuse("reconcile_pending", "wait")
    if set(d["pending"]) - {"host"}:
        refuse("cleanup_pending", "wait")
    d.update(online=True, pending=[], applied=d["revision"])
    d["controls"] = {k: c for k, c in d["controls"].items() if c["action"] != "reduce"}
    return "reconciled", {"effective": True}


def renew(s, e):
    selected(s, e)
    d, r, _, _, _ = parts(s, e)
    if not d["online"] or r in d["controls"] or d["pending"]:
        refuse("reconcile_pending", "wait")
    return "renewed", {}


OPS = dict.fromkeys(
    ["pause", "stop", "disable", "resume", "withdraw", "leave", "suspend"], control
)
OPS.update(reconcile=reconcile, renew=renew)
