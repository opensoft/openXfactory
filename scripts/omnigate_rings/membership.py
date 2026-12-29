from .state import parts, record, refuse


def invitation(s, e):
    _d, r, _, p, _f = parts(s, e)
    i = p["invitation"]
    if (
        p["invite"] in s["invites"]
        or i["issuer"] != e["actor"]
        or i["ring"] != r
        or i["expires"] <= e["at"]
        or i["used"]
        or i["revoked"]
    ):
        refuse("invitation_invalid")
    s["invites"][p["invite"]] = i
    return "invited", {}


def join(s, e):
    r = e["request"]["scope"]["ring"]
    p = e["request"]["payload"]
    f = e["facts"]
    item = s["rings"][r]
    m = s["memberships"].get(r)
    op = e["request"]["operation"]
    if op == "admit":
        if (
            not m
            or m["status"] != "pending"
            or item["mode"] != "moderated"
            or not f.get("steward_ok")
        ):
            refuse("wrong_steward")
        if m["terms"] != item["terms"]:
            refuse("terms_changed")
        m["status"] = "active"
        return "admitted", {}
    if p.get("terms") != item["terms"]:
        refuse("terms_changed")
    if m and m["status"] in ("suspended", "denied"):
        refuse("authority_revoked")
    if item["mode"] == "private" or op == "accept":
        inv = s["invites"].get(p.get("invite"))
        if (
            not inv
            or inv["issuer"] != item["steward"]
            or inv["recipient"] != e["actor"]
            or inv["ring"] != r
            or inv["expires"] <= e["at"]
            or inv["revoked"]
            or inv["used"]
        ):
            refuse("invitation_invalid")
        inv["used"] = True
    pending = item["mode"] == "moderated"
    if m and m["status"] == "active" and m["terms"] == p["terms"]:
        return "joined", {}
    s["memberships"][r] = record(
        "membership",
        person=e["actor"],
        ring=r,
        status="pending" if pending else "active",
        terms=p["terms"],
        generation=m["generation"] + 1 if m else 1,
        affiliated=True,
        expires="9999-12-31T23:59:59Z",
    )
    if pending:
        return "approval_pending", {"stage": "pending"}
    return "joined", {}


OPS = {"invite": invitation, "join": join, "accept": join, "admit": join}
