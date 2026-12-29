"""Idempotency binds trusted actor and operation ID before receipt lookup."""

import json
from hashlib import sha256

from .state import refuse


def fingerprint(actor, request):
    return sha256(
        json.dumps(
            [actor, request], separators=(",", ":"), sort_keys=True, ensure_ascii=False
        ).encode()
    ).hexdigest()


def replay(receipt, digest):
    if receipt["digest"] != digest:
        refuse("request_conflict", "conflict")
    return receipt["decision"].copy()
