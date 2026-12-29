from .fixtures import paired


def test_budget_cases():
    paired(["C01", "C02", "C03", "C04", "X03"])
