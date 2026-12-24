from datetime import datetime

from .budgets import ceilings
from .state import counters, parts, refuse


def available(s, e, a):
    d, r, job, _, f = parts(s, e)
    if (
        not d["online"]
        or f.get("online") == False
        or f.get("zone") != d["zone"]
        or (d["idle_only"] and not f.get("idle"))
        or (not d["battery_ok"] and f.get("battery", True))
    ):
        refuse("unavailable", "wait")
    offsets = [offset for instant, offset in s["offsets"] if instant <= e["at"]]
    if not offsets:
        refuse("unavailable", "wait")
    now = datetime.fromisoformat(e["at"])
    minute = (now.hour * 60 + now.minute + offsets[-1]) % 1440
    for start, end in (d["window"], d["selected"][r]["window"]):
        if not start <= minute < end:
            refuse("unavailable", "wait")
    total, limits = ceilings(d, f)
    used, rings = counters(s, d["id"])
    charge = [x + y for x, y in zip(a["charge"], a["overhead"])]
    if charge[-1] != 1 or not all(charge):
        refuse("invalid_plan")
    held = s["reservations"].get(job)
    cost = (
        [0] * 4
        if held and held["attempt"] == a and held["device"] == d["id"]
        else charge
    )
    for bound, busy in [(total, used), (limits[r], rings.get(r, [0] * 4))]:
        if any(x + y > z for x, y, z in zip(busy, cost, bound)):
            refuse("capacity_exhausted", "wait")
    return charge
