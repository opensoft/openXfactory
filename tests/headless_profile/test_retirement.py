import pytest

from scripts.headless_profile.cases import retirement
from scripts.headless_profile.driver import isolated


@pytest.mark.parametrize("case_id", ["C10", "C11", "C12"])
def test_scenario(case_id):
    with isolated("flat", seed=417) as lane:
        retirement.run(lane, case_id)
        assert lane.checks and len(lane.checks) == len(retirement.EXPECTED[case_id])
        assert tuple(lane.checks) == retirement.EXPECTED[case_id]
