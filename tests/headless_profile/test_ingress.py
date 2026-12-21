import pytest

from scripts.headless_profile.cases import ingress
from scripts.headless_profile.driver import isolated


@pytest.mark.parametrize("case_id", ["C01", "C02"])
def test_scenario(case_id):
    with isolated("flat", seed=417) as lane:
        ingress.run(lane, case_id)
        assert lane.checks and len(lane.checks) == len(ingress.EXPECTED[case_id])
        assert tuple(lane.checks) == ingress.EXPECTED[case_id]
