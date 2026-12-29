from .intake import validate
from .state import parts, refuse


def prepare(s, e):
    d, _r, _j, _p, f = parts(s, e)
    validate(d, d["consent"], e)
    resume = e["request"]["operation"] == "resume_setup"
    if d["state"] != ("restart" if resume else "preparing") or (
        resume and not f.get("checkpoint")
    ):
        refuse("setup_blocked")
    if not all(f.get(k) for k in ("dedicated", "preserved")):
        refuse("setup_blocked")
    if f.get("restart"):
        d["state"] = "restart"
        return "restart_pending", {"stage": "restart"}
    if e["request"]["scope"]["profile"] == "linux" and not (
        f.get("wsl2") and f.get("ubuntu")
    ):
        refuse("setup_blocked")
    d["state"] = "qualifying"
    return "prepared", {"stage": "qualifying"}


def qualify(s, e):
    d, r, _, _p, f = parts(s, e)
    profile = e["request"]["scope"]["profile"]
    t = f.get("test")
    if not t:
        refuse("qualification_missing")
    if (
        d["state"] not in ("ready", "qualifying")
        or r not in d["selected"]
        or profile not in d["selected"][r]["profiles"]
    ):
        refuse("selection_missing")
    if (
        (
            t["ring"],
            t["device"],
            t["profile"],
            t["fixture"],
            t["expected"],
            t["actual"],
            t["revision"],
        )
        != (r, d["id"], profile, "harmless", "ok", "ok", f.get("runtime"))
        or t["expires"] <= e["at"]
        or not all(t[k] for k in ("limits", "refused", "returned", "isolation"))
    ):
        refuse("qualification_failed")
    d["qualified"].setdefault(r, {})[profile] = t["revision"]
    d.setdefault("test_expiry", {}).setdefault(r, {})[profile] = t["expires"]
    d["state"] = "ready"
    return "qualified", {"stage": "ready"}


OPS = {"prepare": prepare, "resume_setup": prepare, "qualify": qualify}
