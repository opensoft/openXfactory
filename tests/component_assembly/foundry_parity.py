"""Keep the parent's attested fixtures as an independent compatibility oracle."""

from pathlib import Path

from scripts.omnigate_rings import compare, loader

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "components/openXmuscle/components/openXfoundry/code/src/openxfoundry"


def test_selected_foundry_matches_reference():
    from openxfoundry import compare as foundry

    assert compare is foundry
    assert Path(compare.__file__).resolve() == SOURCE / "compare.py"
    assert compare.NODE == SOURCE / "read.mjs"
    assert loader.DATA == SOURCE / "data"
    reference = ROOT / "scripts/omnigate_rings/data"
    def fixtures(root):
        return {p.relative_to(root): p.read_bytes() for p in root.rglob("*.json")}

    assert fixtures(reference) == fixtures(loader.DATA)
    assert compare.evaluate() == {
        "families": 40, "variants": 90, "steps": 144, "readers": 2, "differences": 0,
    }
