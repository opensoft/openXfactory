"""All four values are integers: millicores, bytes, bytes and slots."""

import re

from .selections import membership
from .state import parts, record, refuse


def share(raw):
    if not re.fullmatch(r"[0-9]{1,3}(?:\.[0-9]{1,2})?", raw):
        refuse("invalid_plan")
    whole, _, frac = raw.partition(".")
    n = int(whole) * 100 + int(frac.ljust(2, "0"))
    if n > 10000:
        refuse("invalid_plan")
    return n


def valid_window(window):
    return 0 <= window[0] < window[1] <= 1440


def ceilings(d, f):
    if (
        not f.get("enforced")
        or not all(f.get(k) for k in ("safe", "policy_limit", "quantum"))
        or min(f["quantum"]) < 1
        or f["quantum"][3] != 1
    ):
        refuse("limit_unsupported")
    if sum(v["share"] for v in d["selected"].values()) > 10000:
        refuse("invalid_plan")
    device = list(map(min, d["limit"], f["safe"], f["policy_limit"]))
    result = {}
    for k, sel in d["selected"].items():
        cap = [
            (v * sel["share"] // 10000 // q) * q
            for v, q in zip(device[:3], f["quantum"])
        ]
        result[k] = cap + [min(sel["slots"], device[3])]
    return device, result


def proposal(s, d, e, plan):
    selected = {}
    for row in plan["entries"]:
        r = row["ring"]
        if (
            r in selected
            or not valid_window(row["window"])
            or row["slots"] > plan["limit"][3]
            or len(set(row["profiles"])) != len(row["profiles"])
        ):
            refuse("invalid_plan")
        m = membership(s, r, d, e["at"])
        if m["terms"] != row["terms"] or m["generation"] != row["generation"]:
            refuse("terms_changed")
        selected[r] = record(
            "selection",
            share=share(row["percent"]),
            **{
                k: row[k]
                for k in ("slots", "terms", "generation", "profiles", "window")
            },
        )
    if (
        not valid_window(plan["window"])
        or not all(plan["limit"])
        or plan["zone"] != e["facts"].get("zone")
    ):
        refuse("invalid_plan")
    trial = dict(
        d,
        selected=selected,
        **{
            k: v
            for k, v in plan.items()
            if k in ("limit", "zone", "window", "idle_only", "battery_ok")
        },
    )
    total, _limits = ceilings(trial, e["facts"])
    if total != plan["limit"]:
        refuse("invalid_plan")
    return trial


def update(s, e):
    d, _r, _, p, f = parts(s, e)
    trial = proposal(s, d, e, p["plan"]) if "plan" in p else d
    total, limits = ceilings(trial, f)
    if e["request"]["operation"] == "preview":
        unused = [
            max(0, x - sum(y[i] for y in limits.values())) for i, x in enumerate(total)
        ]
        return "previewed", {
            "limits": limits,
            "unused": unused,
            "zone": trial["zone"],
            "window": trial["window"],
        }
    if not f.get("approved") or "plan" not in p or d["state"] == "withdrawn":
        refuse("forbidden")
    if not d["online"] and "host" not in d["pending"]:
        d["pending"].append("host")
    previous = d["selected"]
    _, before = ceilings(d, f)
    d.update(trial)
    d["work"] = True
    d["revision"] += 1
    for ring, cap in before.items():
        if ring not in limits or any(a > b for a, b in zip(cap, limits[ring])):
            d["controls"].setdefault(
                ring, record("control", action="reduce", until=e["at"])
            )
            for item in s["reservations"].values():
                if item["device"] == d["id"] and item["ring"] == ring:
                    item["cancelled"] = True
                    if item["attempt"]["attempt"] not in d["pending"]:
                        d["pending"].append(item["attempt"]["attempt"])
        if (
            ring not in limits
            or previous[ring]["generation"] != d["selected"][ring]["generation"]
            or previous[ring]["terms"] != d["selected"][ring]["terms"]
        ):
            d["qualified"].pop(ring, None)
    if not any(c["action"] == "reduce" for c in d["controls"].values()):
        d["applied"] = d["revision"]
    return "plan_approved", {"selected": sorted(d["selected"])}


OPS = {"approve_plan": update, "preview": update}
