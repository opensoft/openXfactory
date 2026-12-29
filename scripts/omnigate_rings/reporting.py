from .state import counters, parts, record


def usage(s, e):
    d, r, _, _, _ = parts(s, e)
    _, rings = counters(s, d["id"])
    stats = d.get("stats", {})
    scope = (
        sorted(set(d["selected"]) | set(rings) | set(stats))
        if e["actor"] == d["owner"]
        else [r]
    )
    result = {}
    for k in scope:
        value = rings.get(k, [0] * 4)
        status = d["controls"].get(k, {}).get("action", "busy" if value[3] else "idle")
        result[k] = record(
            "usage",
            current=value,
            storage=value[2],
            inactive=status,
            **stats.get(k, {"jobs": 0, "cpu_ms": 0, "peak_memory": 0}),
        )
    return "usage_report", {"usage": result}


OPS = {"usage": usage}
