from .attempts import policy
from .availability import available
from .state import parts, record, refuse


def reserve(s, e):
    d, r, job, _p, f = parts(s, e)
    a = policy(s, e)
    if job in s["reservations"] or job in s.get("retired", []):
        refuse("request_conflict", "conflict")
    charge = available(s, e, a)
    deadline = min(
        a["expires"],
        s["memberships"][r]["expires"],
        d["lease"]["expires"],
        d["consent"]["expires"],
        d.get("test_expiry", {}).get(r, {}).get(a["profile"], a["expires"]),
        *(g["expires"] for g in f["gates"]),
    )
    s["reservations"][job] = record(
        "reservation",
        attempt=a,
        device=d["id"],
        ring=r,
        revision=d["revision"],
        charge=charge,
        status="reserved",
        cancelled=False,
        until=deadline,
    )
    return "reserved", {}


def close(s, e):
    d, r, job, p, f = parts(s, e)
    item = s["reservations"].get(job)
    if not item or item["device"] != d["id"] or item["ring"] != r:
        refuse("scope_mismatch")
    if job not in d["pending"]:
        d["pending"].append(job)
    item["cancelled"] = True
    if e["request"]["operation"] == "terminate":
        if item["status"] == "terminated":
            refuse("request_conflict", "conflict")
        if not f.get("terminated"):
            refuse("cleanup_pending", "wait")
        retained = p.get("retained", item["charge"][2])
        if retained > item["charge"][2]:
            refuse("invalid_plan")
        item.update(status="terminated", charge=[0, 0, retained, 0])
        stats = d.setdefault("stats", {}).setdefault(
            r, {"cpu_ms": 0, "peak_memory": 0, "jobs": 0}
        )
        stats["cpu_ms"] += f.get("cpu_ms", 0)
        stats["peak_memory"] = max(stats["peak_memory"], f.get("peak_memory", 0))
        stats["jobs"] += 1
        return "terminated", {}
    if item["status"] != "terminated" or not f.get("reclaimed"):
        refuse("cleanup_pending", "wait")
    del s["reservations"][job]
    s.setdefault("retired", []).append(job)
    d["pending"].remove(job)
    return "reclaimed", {}


OPS = {"reserve": reserve, "terminate": close, "reclaim": close}
