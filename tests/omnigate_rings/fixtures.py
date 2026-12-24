"""Fixture-only constructors. No service, clock, filesystem or evaluator imports."""

VERSION = "candidate.1"
NOW = "2026-01-01T12:00:00Z"
END = "2026-01-01T13:00:00Z"
G = 2**30
OFFER = [8000, 16 * G, 80 * G, 3]
ROLES = {
    "discover": "public",
    "verify": "person",
    "link": "person",
    "join": "person",
    "accept": "person",
    "leave": "person",
    "provision": "factory",
    "invite": "steward",
    "admit": "steward",
    "suspend": "steward",
    "prepare": "installer",
    "resume_setup": "installer",
    "qualify": "broker",
    "renew": "broker",
    "dispatch": "source",
    "reserve": "scheduler",
    "deliver": "host",
    "accept_result": "domain",
    "terminate": "host",
    "reclaim": "host",
    "reconcile": "host",
}


def record(kind, **fields):
    return dict(kind=kind, schema_version=VERSION, **fields)


def selection(bps, slots=1):
    return record(
        "selection",
        share=bps,
        slots=slots,
        terms=1,
        generation=1,
        profiles=["linux"],
        window=[0, 1440],
    )


def split():
    return {
        i: selection(b, n)
        for i, b, n in zip(["a", "x", "y", "z"], [5000, 2500, 1250, 1250], [2, 1, 1, 1])
    }


def device(id):
    return record(
        "installation",
        id=id,
        owner="owner",
        person="person",
        route="personal",
        tier="volunteer",
        state="ready",
        revision=1,
        applied=1,
        selected=split() if id == "pc1" else {"b": selection(10000, 3)},
        limit=OFFER.copy(),
        zone="Etc/UTC",
        window=[0, 1440],
        idle_only=True,
        battery_ok=False,
        consent=record(
            "consent",
            installation=id,
            owner="owner",
            purpose="install",
            config="ubuntu",
            release="v2",
            reporting="usage",
            start=NOW,
            expires=END,
        ),
        work=True,
        lease=record(
            "binding",
            installation=id,
            worker="worker-" + id,
            profile="successor",
            rings=list("abxyz"),
            expires=END,
        ),
        qualified={i: {"linux": 1} for i in "abxyz"},
        controls={},
        pending=[],
        online=True,
    )


def ring(id):
    private = id in ("a", "b")
    return record(
        "ring",
        id=id,
        label="clinic" if private else "public-" + id,
        instance="tenant-" + id if private else None,
        steward="steward-" + id,
        source="source-" + id,
        terms=1,
        mode="private" if private else ("moderated" if id == "z" else "open"),
        data="released" if private else "public",
        work_class="compute",
        tier="volunteer",
    )


def member(id):
    return record(
        "membership",
        person="person",
        ring=id,
        status="active",
        terms=1,
        generation=1,
        affiliated=True,
        expires=END,
    )


def world():
    return {
        "clock": NOW,
        "offsets": [[NOW, 0], ["2026-01-02T00:00:00Z", 0]],
        "participant": record(
            "participant", person="person", verified=True, subjects=["issuer-1:p1"]
        ),
        "devices": {id: device(id) for id in ("pc1", "pc2")},
        "rings": {i: ring(i) for i in "abxyz"},
        "memberships": {i: member(i) for i in "abxyz"},
        "invites": {},
        "reservations": {},
    }


def event(
    op,
    r="a",
    d="pc1",
    job="j1",
    *,
    actor=None,
    seq=1,
    rev=1,
    at=NOW,
    facts=None,
    profile="linux",
    **payload,
):
    role = ROLES.get(op, "owner")
    if role in ("steward", "source"):
        role += "-" + r
    return {
        "actor": actor or role,
        "at": at,
        "facts": {} if facts is None else facts,
        "request": record(
            "request",
            operation_id="op-" + str(seq),
            operation=op,
            scope={"device": d, "ring": r, "profile": profile, "attempt": job},
            expected_revision=rev,
            payload=payload,
        ),
    }


def paired(ids):
    """Verify manually specified positive and negative controls before implementation."""
    import json
    from pathlib import Path

    for family in ids:
        base = (
            Path(__file__).resolve().parents[2]
            / "scripts/omnigate_rings/data/cases"
            / family
        )
        decisions = []
        inputs = []
        for v in ("permit", "constrain"):
            initial, expected = [
                json.loads((base / (v + "." + ext + ".json")).read_text())
                for ext in ("input", "expected")
            ]
            assert initial["case"] == family == expected["case"]
            assert initial["variant"] == v == expected["variant"]
            assert len(initial["events"]) == len(expected["steps"]) > 0
            assert [e["request"]["operation_id"] for e in initial["events"]] == [
                s["decision"]["operation_id"] for s in expected["steps"]
            ]
            decisions.append(expected["steps"])
            inputs.append((initial["events"], initial["initial"]))
        assert inputs[0] != inputs[1] and decisions[0] != decisions[1]
        assert any(s["decision"]["outcome"] == "allow" for s in decisions[0])
        assert any(s["decision"]["outcome"] != "allow" for s in decisions[1])


def replay_cases(*families):
    import json
    from pathlib import Path

    from scripts.omnigate_rings.decisions import Engine

    for family in families:
        root = (
            Path(__file__).resolve().parents[2]
            / "scripts/omnigate_rings/data/cases"
            / family
        )
        paths = list(root.glob("*.input.json"))
        assert paths
        for path in paths:
            data = json.loads(path.read_text())
            expected = json.loads(
                path.with_name(path.name.replace(".input.", ".expected.")).read_text()
            )
            eng = Engine(data["initial"])
            for e, step in zip(data["events"], expected["steps"], strict=True):
                result = eng.apply(e)
                assert result == step, (
                    path.name,
                    family,
                    step["decision"],
                    result["decision"],
                )


def attempt(r="a", d="pc1", job="j1", **changes):
    return record(
        "attempt",
        **dict(
            {
                "job": "job-" + job,
                "attempt": job,
                "ring": r,
                "device": d,
                "source": "source-" + r,
                "tenant": "tenant-" + r if r in ("a", "b") else None,
                "worker": "worker-" + d,
                "profile": "linux",
                "destination": "result-" + r,
                "classification": "released" if r in ("a", "b") else "public",
                "expires": END,
                "charge": [300, 200, 4096, 1],
                "overhead": [30, 10, 0, 0],
                "size": 8,
            },
            **changes,
        ),
    )


def capacity(**extra):
    return dict(
        {
            "safe": OFFER.copy(),
            "policy_limit": OFFER.copy(),
            "quantum": [1, 1, 1, 1],
            "idle": True,
            "battery": False,
            "zone": "Etc/UTC",
            "enforced": True,
        },
        **extra,
    )


def gates(a):
    return [
        record(
            "gate",
            attempt=a["attempt"],
            issuer=issuer,
            stage=stage,
            passed=True,
            expires=END,
        )
        for stage, issuer in [
            ("release", a["source"]),
            ("isolation", "host"),
            ("result", "domain"),
        ]
    ]


def offer(
    op="dispatch", r="a", d="pc1", job="j1", *, seq=1, rev=1, at=NOW, a=None, **extra
):
    a = a or attempt(r, d, job)
    facts = dict(capacity(), runtime=1, affiliated=True, gates=gates(a), origin=dict(a))
    facts.update(extra)
    return event(op, r, d, job, seq=seq, rev=rev, at=at, attempt=a, facts=facts)


def reservation(a=None, status="running", charge=None):
    a = a or attempt()
    return record(
        "reservation",
        attempt=a,
        device=a["device"],
        ring=a["ring"],
        revision=1,
        charge=charge or [330, 210, 4096, 1],
        status=status,
        cancelled=False,
        until=END,
    )


def plan(entries=None, limit=None):
    if entries is None:
        entries = [("a", "50", 2), ("x", "25", 1), ("y", "12.5", 1), ("z", "12.5", 1)]
    return record(
        "plan",
        limit=limit or OFFER.copy(),
        zone="Etc/UTC",
        window=[0, 1440],
        idle_only=True,
        battery_ok=False,
        entries=[
            {
                "ring": r,
                "percent": p,
                "slots": n,
                "terms": 1,
                "generation": 1,
                "profiles": ["linux"],
                "window": [0, 1440],
            }
            for r, p, n in entries
        ],
    )


def edit(entries=None, limit=None, **kw):
    return event(
        "approve_plan", plan=plan(entries, limit), facts=capacity(approved=True), **kw
    )


def race():
    w = world()
    for r in ("a", "x"):
        w["reservations"][r] = reservation(attempt(r, job=r))
    return w
