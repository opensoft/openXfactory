"""Semantic cross-checks for declarations. No assertion of live behavior."""

from .authority import parity
from .bindings import check_bindings
from .document import require
from .equivalence import overlay


def validate(profile, inventory):
    callers = inventory["callers"]
    require(
        len(callers) == len({c["name"] for c in callers}) == len({c["identity"] for c in callers}),
        "dedicated-identities",
    )
    owners = {c["owner"] for c in callers} | {j["owner"] for j in inventory["jobs"]}
    approvals = [profile["approval"], inventory["review"], profile["release"]["approval"]]
    if profile["source"] == "pilot":
        pilot = profile["pilot"]
        approvals.append(pilot["approval"])
        require(
            all(pilot[k] != profile["release"][k] for k in ("commit", "manifest")),
            "conflicting-pins",
        )
    require(all(record["owner"] not in owners for record in approvals), "self-approval")
    compatibility = profile["compatibility"]
    require(profile["withdrawals"] == compatibility["withdrawals"], "withdrawal-source")
    window = compatibility["ingress"]
    require(
        window["end"] - window["start"]
        >= window["longest_cadence"]
        >= max(c["cadence_seconds"] for c in callers),
        "ingress-window",
    )
    history = compatibility["history"]
    if history["type"] == "upgrade":
        require(
            compatibility["candidate"] != history["previous"]
            and compatibility["candidate"] != history["eligible"],
            "missing-predecessor",
        )
    check_bindings(profile, inventory)
    overlay(profile["overlay"], min(b["retry"]["attempts"] for b in profile["bindings"]))
    return parity(profile)
