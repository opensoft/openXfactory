from .state import current, parts, refuse


def verify_route(route, f):
    if not f.get("eligible") or not f.get("policy") or f.get("credential", True):
        refuse("route_blocked")
    if route == "managed":
        if not f.get("tenant_ok") or not f.get("compliant"):
            refuse("route_blocked")
    elif f.get("managed", True):
        refuse("route_blocked")


def validate(d, c, e):
    f = e["facts"]
    verify_route(d["route"], f)
    if not all(f.get(k) for k in ("signed", "integrity", "compatible")):
        refuse("release_unverified")
    if d["state"] == "withdrawn":
        refuse("authority_revoked")
    if (
        not c
        or not current(c["start"], e["at"], c["expires"])
        or c["owner"] != d["owner"]
        or c["installation"] != d["id"]
        or c["purpose"] != "install"
        or any(c[k] != f.get(k) for k in ("config", "release", "reporting"))
    ):
        refuse("consent_expired")


def choose(s, e):
    d, _, _, p, f = parts(s, e)
    verify_route(p["route"], f)
    if d["state"] not in ("eligible", "awaiting") and p["route"] != d["route"]:
        refuse("route_blocked")
    d["route"] = p["route"]
    if d["state"] == "eligible":
        d["state"] = "awaiting"
    return "route_chosen", {}


def approve(s, e):
    d, _, _, p, _f = parts(s, e)
    validate(d, p.get("consent"), e)
    d.update(
        state="preparing",
        consent=p["consent"],
        work=False,
        selected={},
        qualified={},
        revision=d["revision"] + 1,
    )
    return "install_approved", {"stage": "preparing"}


OPS = {"choose_route": choose, "approve_install": approve}
