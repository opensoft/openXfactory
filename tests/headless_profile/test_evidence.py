import pytest

from scripts.headless_profile.cases import evidence
from scripts.headless_profile.driver import isolated


@pytest.mark.parametrize("case_id", ["H17", "H22", "H23", "H24"])
def test_scenario(case_id):
    with isolated("flat", seed=417) as lane:
        evidence.run(lane, case_id)
        assert lane.checks and len(lane.checks) == len(evidence.EXPECTED[case_id])
        assert tuple(lane.checks) == evidence.EXPECTED[case_id]
