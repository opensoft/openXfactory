from .state import current, parts, refuse


def membership(s, r, d, at):
    m = s["memberships"].get(r)
    if (
        not m
        or m["status"] != "active"
        or m["person"] != d["person"]
        or m["ring"] != r
        or not m["affiliated"]
    ):
        refuse("authority_revoked")
    if m["expires"] <= at:
        refuse("authority_expired")
    if m["terms"] != s["rings"][r]["terms"]:
        refuse("terms_changed")
    return m


def selected(s, e):
    d, r, _, _, f = parts(s, e)
    at = e["at"]
    m = membership(s, r, d, at)
    c = d["consent"]
    if not f.get("affiliated") or d["state"] == "withdrawn" or not c:
        refuse("authority_revoked")
    if (
        not current(c["start"], at, c["expires"])
        or c["installation"] != d["id"]
        or c["owner"] != d["owner"]
        or c["purpose"] != "install"
    ):
        refuse("authority_expired")
    x = d["selected"].get(r)
    profile = e["request"]["scope"]["profile"]
    if (
        not d["work"]
        or not x
        or x["generation"] != m["generation"]
        or profile not in x["profiles"]
    ):
        refuse("selection_missing")
    if x["terms"] != m["terms"]:
        refuse("terms_changed")
    b = d["lease"]
    if (
        b["profile"] != "successor"
        or b["installation"] != d["id"]
        or r not in b["rings"]
    ):
        refuse("binding_missing")
    if b["expires"] <= at:
        refuse("authority_expired")
    if (
        d["state"] != "ready"
        or not f.get("runtime")
        or d["qualified"].get(r, {}).get(profile) != f["runtime"]
        or d.get("test_expiry", {}).get(r, {}).get(profile, b["expires"]) <= at
    ):
        refuse("qualification_missing")
    if s["rings"][r]["tier"] == "managed" and d["tier"] != "managed":
        refuse("release_denied")
    return x
