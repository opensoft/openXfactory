import pytest

from scripts.headless_profile.cases import schedule
from scripts.headless_profile.driver import isolated


@pytest.mark.parametrize("case_id", ["H01", "H02", "H03", "H04", "H05"])
def test_scenario(case_id):
    with isolated("flat", seed=417) as lane:
        schedule.run(lane, case_id)
        assert lane.checks and len(lane.checks) == len(schedule.EXPECTED[case_id])
        assert tuple(lane.checks) == schedule.EXPECTED[case_id]
