import pytest

from scripts.headless_profile.cases import admission
from scripts.headless_profile.driver import isolated


@pytest.mark.parametrize("case_id", ["H06", "H07", "H08", "H09", "H10", "H12"])
def test_scenario(case_id):
    with isolated("flat", seed=417) as lane:
        admission.run(lane, case_id)
        assert lane.checks and len(lane.checks) == len(admission.EXPECTED[case_id])
        assert tuple(lane.checks) == admission.EXPECTED[case_id]
