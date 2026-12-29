"""Pure checks on already authenticated proof, grants and authorized field sets."""

from .document import load

load("openxmesh")
from openxmesh.disclosure import deliver, project

__all__ = ["authenticate", "human_decision", "deliver", "project"]


def authenticate(grant, client, now):
    if (
        grant.get("client") != client
        or not grant.get("identity")
        or grant.get("current") is not True
        or type(grant.get("expiry")) is not int
        or grant["expiry"] <= now
    ):
        return False
    if grant.get("principal") == "browser":
        return (
            grant.get("session") == client
            and grant.get("origin") is True
            and grant.get("csrf") is True
        )
    return (
        grant.get("principal") in ("machine", "delegated")
        and grant.get("session") is None
        and all(grant.get(k) for k in ("issuer", "approver", "audit"))
    )


def human_decision(proof, decision, intent):
    if proof is None:
        return "blocked"
    if (
        proof.get("principal") == "human"
        and decision
        and intent
        and proof.get("decision") == decision
        and proof.get("intent") == intent
        and all(proof.get(k) is True for k in ("authenticated", "fresh", "role", "current"))
    ):
        return "record"
    return "refused"
