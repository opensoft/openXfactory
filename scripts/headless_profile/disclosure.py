"""Pure checks on already authenticated proof, grants and authorized field sets."""

from .document import require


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


def deliver(packet):
    options = packet.get("options")
    require(
        packet.get("situation")
        and packet.get("evidence")
        and isinstance(options, dict)
        and 1 <= len(options) <= 3
        and all(options.values())
        and packet.get("recommendation") in options
        and packet.get("silence") == "blocked",
        "parked-delivery",
    )
    return "parked"


def project(surface, records, rights, subject=None):
    require(surface in ("total", "list", "cache", "projection", "export", "evidence"), "surface")
    visible = {
        key: {field: row[field] for field in rights[key] if field in row}
        for key, row in records.items()
        if rights.get(key) and subject in (None, key)
    }
    return len(visible) if surface == "total" else visible
