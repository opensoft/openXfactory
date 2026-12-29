from copy import deepcopy
import pytest

from scripts.headless_profile import receipts as r
from scripts.headless_profile.document import Finding


def example():
    request = r.scope("flat", 41)
    rows = {
        k: r.row(k, labels, r.reference(r.challenge(request["run"], k)), *r.expected_counts(k))
        for k, labels in r.expected().items()
    }
    controls = {
        "positive": {
            "reference": r.reference(r.challenge(request["run"], "positive")),
            "submissions": 1,
            "effects": 1,
        },
        "negative": {
            "reference": r.reference(r.challenge(request["run"], "negative")),
            "submissions": 2,
            "effects": 2,
            "finding": "duplicate-execution",
        },
    }
    report = r.report(request, list(rows.values()), controls, r.parity_digest(41))
    return r.seal(request, report), report


@pytest.mark.parametrize("case_id", ["K11", "K12", "K13", "K14"])
def test_scenario(case_id):
    scope, report = example()
    if case_id == "K11":
        result = r.verify(scope, report)
        assert result["hosted"] == result["managed"] == result["real_data"] == "unverified"
    elif case_id == "K12":
        for field, value in [("outcome", "skipped"), ("assertions", 0), ("expected", [])]:
            changed = deepcopy(report)
            changed["receipts"][0][field] = value
            with pytest.raises(Finding):
                r.verify(r.seal(scope, changed), changed)
    elif case_id == "K13":
        assert r.verify(scope, report)["scope"] == "fixture-only"
        with pytest.raises(Finding):
            r.verify(scope | {"approved": False}, report)
    else:
        with pytest.raises(Finding):
            r.verify(scope | {"environment": "hosted"}, report)


@pytest.mark.parametrize(
    "change",
    [
        "omit",
        "duplicate",
        "skip",
        "empty",
        "replay",
        "wrong-binding",
        "escalate",
        "cleanup",
        "extra",
        "defect",
        "no-setup",
    ],
)
def test_no_fabricated_pass(change):
    scope, report = example()
    first = report["receipts"][0]
    if change == "omit":
        report["receipts"].pop()
    elif change == "duplicate":
        report["receipts"][-1] = first
    elif change == "skip":
        first["outcome"] = "skipped"
    elif change == "empty":
        first["assertions"] = 0
    elif change == "replay":
        scope = r.scope("flat", 41)
    elif change == "wrong-binding":
        first["challenge"] = "0" * 64
    elif change == "escalate":
        report["environment"] = "managed"
    elif change == "cleanup":
        first["teardown"] = 0
    elif change == "extra":
        report["raw"] = "private"
    elif change == "defect":
        report["controls"]["negative"]["effects"] = 1
    else:
        first["setup"] = 0
    with pytest.raises(Finding):
        r.verify(r.seal(scope, report), report)


def test_case_transplant_and_local_duplicate():
    scope, report = example()
    other = r.scope("flat", 41)
    swapped = report | {"run": other["run"]}
    with pytest.raises(Finding, match="replayed"):
        r.verify(r.seal(other, swapped), swapped)
    row = next(x for x in report["receipts"] if x["case"] == "H24")
    row.update(submissions=2, effects=2)
    with pytest.raises(Finding, match="counts"):
        r.verify(r.seal(scope, report), report)
