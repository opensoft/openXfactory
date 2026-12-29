from .state import refuse


def signup(s, e):
    p = s["participant"]
    op = e["request"]["operation"]
    if op == "discover":
        return "listed", {
            "directory": [
                r
                for _, r in sorted(s["rings"].items())
                if r["mode"] != "private" and r["instance"] is None
            ]
        }
    link = op == "link"
    if link and not p["verified"] or not e["facts"].get("both" if link else "proof"):
        refuse("unverified")
    subject = e["request"]["payload"]["subject"]
    if ":" not in subject or (
        not link and p["subjects"] and subject not in p["subjects"]
    ):
        refuse("unverified")
    if subject not in p["subjects"]:
        p["subjects"].append(subject)
    p["verified"] = True
    return ("linked" if link else "verified"), {}


OPS = dict.fromkeys(["verify", "discover", "link"], signup)
