"""Deterministic single-process reference, not a live authorization service."""

from copy import deepcopy
from threading import RLock

from .loader import Invalid, check
from .replay import fingerprint, replay
from .state import Refusal, counters, record, refuse

ROLES = {
    **dict.fromkeys(["verify", "link", "join", "accept", "leave"], "person"),
    **dict.fromkeys(
        [
            "choose_route",
            "approve_install",
            "approve_plan",
            "preview",
            "pause",
            "stop",
            "resume",
            "disable",
            "withdraw",
        ],
        "owner",
    ),
    **dict.fromkeys(["prepare", "resume_setup"], "installer"),
    **dict.fromkeys(["deliver", "terminate", "reclaim", "reconcile"], "host"),
    **dict.fromkeys(["renew", "qualify"], "broker"),
    "reserve": "scheduler",
    "accept_result": "domain",
    "provision": "factory",
}


def authorize(s, e):
    req = e["request"]
    op = req["operation"]
    scope = req["scope"]
    actor = e["actor"]
    d = s["devices"].get(scope["device"])
    ring = s["rings"].get(scope["ring"], {})
    if op == "discover":
        return
    if op == "verify" and actor == s["participant"]["person"]:
        return
    if (
        op in ("verify", "link", "join", "accept", "leave")
        and actor == s["participant"]["person"]
        and not d
    ):
        if op not in ("verify", "link") and not s["participant"]["verified"]:
            refuse("unverified")
        return
    if (
        op == "approve_install"
        and actor == s["participant"]["person"]
        and d
        and d["owner"] != actor
    ):
        refuse("owner_pending", "wait")
    if not d or d["id"] != scope["device"]:
        refuse("forbidden")
    allowed = ROLES.get(op)
    if allowed == "person":
        allowed = s["participant"]["person"]
    elif allowed == "owner":
        allowed = d["owner"]
    elif op == "usage" and actor == d["owner"]:
        return
    elif op == "dispatch":
        allowed = ring.get("source")
    elif op in ("invite", "admit", "suspend", "usage"):
        allowed = ring.get("steward")
    if actor != allowed:
        refuse("forbidden")
    if op not in ("verify", "link") and (
        not s["participant"]["verified"] or d["person"] != s["participant"]["person"]
    ):
        refuse("unverified")
    if e["facts"].get("revoked") and op not in (
        "withdraw",
        "terminate",
        "reclaim",
        "reconcile",
        "leave",
        "suspend",
        "stop",
    ):
        refuse("authority_revoked")


def observe(s, e):
    """Trusted revocation and host facts survive rollback of a rejected request."""
    scope = e["request"]["scope"]
    op = e["request"]["operation"]
    ring = scope["ring"]
    d = s["devices"].get(scope["device"])
    if not d:
        return
    if op == "qualify":
        d["qualified"].get(ring, {}).pop(scope["profile"], None)
    if op in ("deliver", "reserve", "dispatch", "accept_result", "renew"):
        facts = e["facts"]
        if facts.get("online") is False:
            d["online"] = False
        if facts.get("affiliated") is False and ring in s["memberships"]:
            s["memberships"][ring]["status"] = "suspended"


def handlers():
    from . import (
        attempts,
        budgets,
        controls,
        intake,
        membership,
        participation,
        reporting,
        reservations,
        rings,
        setup,
    )

    return {
        **participation.OPS,
        **intake.OPS,
        **setup.OPS,
        **rings.OPS,
        **membership.OPS,
        **attempts.OPS,
        **budgets.OPS,
        **reservations.OPS,
        **controls.OPS,
        **reporting.OPS,
    }


class Engine:
    def __init__(self, state):
        self.state = deepcopy(state)
        self.lock = RLock()
        self.handlers = handlers()
        self.receipts = {}

    def apply(self, event):
        with self.lock:
            return self._step(deepcopy(event))

    def _step(self, e):
        req = e["request"]
        op = req.get("operation")
        key = req.get("operation_id", "invalid")
        device = req.get("scope", {}).get("device")
        d = self.state["devices"].get(device, {})
        visible = False
        prior = False
        digest = None
        view = {}
        mutate = op not in ("preview", "discover", "usage")
        try:
            if req.get("schema_version") != "candidate.1":
                refuse("unsupported")
            check("request", req)
            authorize(self.state, e)
            visible = op != "discover" and not (
                op == "usage" and e["actor"] != d.get("owner")
            )
            digest = fingerprint(e["actor"], req)
            if mutate and key in self.receipts:
                decision = replay(self.receipts[key], digest)
                prior = True
            else:
                if e["at"] < self.state["clock"]:
                    refuse("authority_expired")
                if mutate and d and req["expected_revision"] != d["revision"]:
                    refuse("stale_revision", "conflict")
                observe(self.state, e)
                if op not in self.handlers:
                    refuse("unsupported")
                candidate = deepcopy(self.state)
                reason, view = self.handlers[op](candidate, e)
                rev = (
                    candidate["devices"].get(device, {}).get("revision")
                    if visible
                    else None
                )
                decision = record(
                    "decision",
                    operation_id=key,
                    outcome="allow",
                    reason=reason,
                    revision=rev,
                    effects=[reason] if mutate else [],
                    work_grants=int(reason == "reserved"),
                )
                self.state = candidate
        except (Refusal, Invalid, KeyError, TypeError, IndexError) as fault:
            if isinstance(fault, Refusal) and fault.reason == "cleanup_pending":
                self.state = candidate
            stop = fault if isinstance(fault, Refusal) else Refusal("malformed", "deny")
            decision = record(
                "decision",
                operation_id=key,
                outcome=stop.outcome,
                reason=stop.reason,
                revision=d.get("revision") if visible else None,
                effects=[],
                work_grants=0,
            )
        if mutate and digest and key not in self.receipts:
            self.receipts[key] = record(
                "receipt",
                actor=e["actor"],
                operation=op,
                scope=req["scope"],
                digest=digest,
                at=e["at"],
                decision=deepcopy(decision),
            )
        self.state["clock"] = max(self.state["clock"], e["at"])
        # These counters are for the offline comparator. Only the scoped view is for callers.
        total, rings = counters(self.state, device)
        delivered = not prior and decision["reason"] == "delivered"
        accepted = not prior and decision["reason"] == "accepted"
        return {
            "decision": decision,
            "replayed": prior,
            "bytes_released": req["payload"]["attempt"]["size"] if delivered else 0,
            "accepted_results": int(accepted),
            "device": total,
            "rings": rings,
            "pending": sorted(self.state["devices"].get(device, {}).get("pending", [])),
            "view": view,
        }
