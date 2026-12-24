import json
from pathlib import Path

from scripts.omnigate_rings.compare import independent
from scripts.omnigate_rings.decisions import Engine
from scripts.omnigate_rings.loader import check
from scripts.omnigate_rings.reader import run

from .fixtures import (
    END,
    attempt,
    edit,
    event,
    offer,
    record,
    reservation,
    world,
)


def exercise(w, events):
    vector = record("input", case="probe", variant="control", initial=w, events=events)
    result = run(vector)
    assert independent(vector) == result
    return [item["decision"]["reason"] for item in result["steps"]]


def test_reductions_cannot_silently_resume_paused_work():
    events = [
        event("pause", until=END),
        edit(
            [("a", "25", 2), ("x", "25", 1), ("y", "12.5", 1), ("z", "12.5", 1)],
            rev=2,
            seq=2,
        ),
        event("reconcile", seq=3, rev=3, facts={"online": True, "confirmed": True}),
        offer("reserve", seq=4, rev=3),
    ]
    assert exercise(world(), events) == [
        "draining",
        "plan_approved",
        "reconciled",
        "unavailable",
    ]


def test_failed_qualification_invalidates_a_prior_pass():
    w = world()
    e = event("qualify", facts={"runtime": 2})
    assert exercise(w, [e, offer("reserve", seq=2)]) == [
        "qualification_missing",
        "qualification_missing",
    ]


def test_failed_release_cannot_resume_after_reconnect():
    w = world()
    w["reservations"]["j1"] = reservation(status="reserved")
    assert exercise(w, [offer("deliver", online=False), offer("deliver", seq=2)]) == [
        "unavailable",
        "unavailable",
    ]


def test_late_authority_and_lease_rechecks():
    w = world()
    assert exercise(w, [offer("reserve"), offer("deliver", seq=2, at=END)]) == [
        "reserved",
        "authority_expired",
    ]
    assert (
        exercise(
            w,
            [
                offer("reserve"),
                offer("reserve", seq=2, job="j2", affiliated=False),
                offer("deliver", seq=3),
            ],
        )[-1]
        == "authority_revoked"
    )


def test_no_grant_on_invalid_resource_evidence():
    w = world()
    assert exercise(w, [offer("dispatch", quantum=[0, 1, 1, 1])]) == [
        "limit_unsupported"
    ]
    assert exercise(w, [offer("reserve", a=attempt(charge=[0, 0, 0, 0]))]) == [
        "invalid_plan"
    ]


def test_documented_records():
    doc = (
        Path(__file__).resolve().parents[2]
        / "specs/051-omnigate-ring-contracts/contracts/decisions.md"
    ).read_text()
    for block in doc.split("```json")[1:]:
        example = json.loads(block.split("```")[0])
        check(example["kind"], example)


def test_links_before_installation():
    w = world()
    w["devices"] = {}
    w["memberships"] = {}
    assert exercise(
        w,
        [
            event("link", subject="issuer2:p", facts={"both": True}),
            event("join", "x", terms=1, seq=2),
        ],
    ) == ["linked", "joined"]


def test_disallow_unrelated_payload_in_existing_mutation():
    e = Engine(world())
    assert e.apply(event("withdraw", terms=1))["decision"]["reason"] == "malformed"
    assert e.state == world()
