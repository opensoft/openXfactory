import pytest

from scripts.headless_profile.cases import access
from scripts.headless_profile.driver import isolated


@pytest.mark.parametrize(
    "case_id",
    [
        "A01",
        "A02",
        "A03",
        "A04",
        "A05",
        "A06",
        "A07",
        "A08",
        "A09",
        "A10",
        "A11",
        "A12",
        "A13",
        "A14",
        "A15",
        "A16",
        "A17",
    ],
)
def test_active_route(case_id):
    with isolated("flat", seed=417) as lane:
        access.run(lane, case_id)
        assert lane.checks and len(lane.checks) == len(access.EXPECTED[case_id])
        assert tuple(lane.checks) == access.EXPECTED[case_id]


def test_permit_cannot_hide_a_denial(monkeypatch):
    from scripts.headless_profile.document import Finding

    with isolated("flat") as lane:
        original = lane.call

        def divergent(path, *args, **kwargs):
            result = original(path, *args, **kwargs)
            if path == "/rpc/command" and result["status"] == "pending":
                result["status"] = "deny"
            return result

        monkeypatch.setattr(lane, "call", divergent)
        with pytest.raises(Finding, match="permit"):
            access.authority_matrix(lane)
