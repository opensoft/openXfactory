"""Reference authorization over trusted observations, never asserted request fields."""

from .document import DATA, Finding, parse, require

CURRENT = (
    "client",
    "actor",
    "tenant",
    "target",
    "subject",
    "purpose",
    "consent",
    "installation",
    "stack",
    "layer",
    "job",
    "admitted",
)


def facts():
    """The neutral positive control from which the reviewed deltas are applied."""
    return dict(
        dict.fromkeys(CURRENT, True),
        grant=True,
        terminal=False,
        sink=True,
        dispatched=False,
        unavailable=None,
        origin="client",
        identity="one",
        resource="resource",
        policy=2,
        correlation="request",
        intent="original",
        revision=3,
        observed=3,
        approval=["original", 3],
    )


def _outcome(s):
    if s.get("terminal") is not False:
        return "terminal"
    if s.get("sink") is not True:
        return "suspend" if s.get("dispatched") is not False else "unavailable"
    if s.get("unavailable", True) is not None:
        return "unavailable"
    if s.get("grant") is not True:
        return "revoked"
    if (
        s.get("origin") not in ("client", "tool", "worker", "schedule")
        or any(s.get(k) is not True for k in CURRENT)
        or not all(s.get(k) for k in ("identity", "intent", "policy", "correlation", "resource"))
    ):
        return "deny"
    if type(s.get("revision")) is not int or s["revision"] != s.get("observed"):
        return "stale"
    if s.get("approval") != [s["intent"], s["observed"]]:
        return "missing-approval"
    return "permit"


def decide(state):
    outcome = _outcome(state)
    ready = state.get("sink") is True
    record = None
    if ready:
        record = {key: state.get(key) for key in ("identity", "resource", "policy", "correlation")}
        record.update(outcome=outcome, source=state.get("unavailable"))
    return dict(
        outcome=outcome,
        ready=ready and outcome != "unavailable",
        record=record,
        allowed=outcome == "permit" and state.get("dispatched") is False,
        terminal=outcome != "permit" and state.get("dispatched") is False,
    )


def parity(profile, evaluate=None):
    matrix = parse((DATA / "authority.json").read_bytes())["paths"]
    count = 0
    for binding in profile["bindings"]:
        for path in binding["paths"]:
            transport = path["transport"]
            cases = matrix.get(transport, [])
            require(len(cases) == len({c["case"] for c in cases}) == 8, "case-coverage")
            for case in cases:
                inputs = facts() | case["changes"]
                if transport == "schedule":
                    inputs["origin"] = "schedule"
                name = case["case"]
                result = (
                    evaluate(binding, transport, name, inputs)
                    if evaluate
                    else decide(inputs)["outcome"]
                )
                if result != case["expected"]:
                    raise Finding("parity " + binding["id"] + " " + transport + " " + name)
                count += 1
    return count
