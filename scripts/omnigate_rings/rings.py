from .state import parts, refuse


def provision(s, e):
    _d, r, _j, p, _f = parts(s, e)
    ring = p["ring"]
    if ring["id"] != r or (ring["mode"] == "private") != (ring["instance"] is not None):
        refuse("wrong_steward")
    if ring["mode"] != "private" and ring["data"] != "public":
        refuse("wrong_steward")
    for key, other in s["rings"].items():
        if key == r and other != ring:
            refuse("wrong_steward")
        if key != r and (
            ring["source"] == other["source"]
            or ring["instance"]
            and ring["instance"] == other["instance"]
        ):
            refuse("wrong_steward")
    s["rings"][r] = ring
    return "provisioned", {"identity": r}


OPS = {"provision": provision}
