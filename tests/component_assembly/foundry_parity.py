"""Explicit integration test for a recursively initialized component tree."""

from pathlib import Path

from scripts.omnigate_rings import compare as reference

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "components/openXmuscle/components/openXfoundry/code/src"


def test_selected_foundry_matches_reference(monkeypatch):
    # The general suite runs without submodules. The component job explicitly
    # selects this file after verifying the entire graph and its digests.
    monkeypatch.syspath_prepend(str(SOURCE))
    from openxfoundry import compare as foundry

    assert Path(foundry.__file__).resolve() == SOURCE / "openxfoundry/compare.py"
    families = set()
    variants = steps = 0
    for (data, expected), (sample, observations) in zip(
        reference.collect(), foundry.collect(), strict=True
    ):
        label = f"{data['case']}/{data['variant']}"
        reference.equal(data, sample, label + ".input")
        reference.equal(expected, observations, label + ".expected")
        for reader in (reference.run, reference.independent, foundry.run, foundry.independent):
            reference.compare(expected, reader(data))
        families.add(data["case"])
        variants += 1
        steps += len(expected["steps"])
    assert (len(families), variants, steps) == (40, 90, 144)
