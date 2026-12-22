import pytest

from scripts.headless_profile.cases import restore
from scripts.headless_profile.driver import isolated


@pytest.mark.parametrize("case_id", ["H11", "H13"])
def test_scenario(case_id):
    with isolated("flat", seed=417) as lane:
        restore.run(lane, case_id)
        assert lane.checks and len(lane.checks) == len(restore.EXPECTED[case_id])
        assert tuple(lane.checks) == restore.EXPECTED[case_id]
