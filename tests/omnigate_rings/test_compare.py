import os
import subprocess
import sys
from copy import deepcopy
from pathlib import Path

import pytest

from scripts.omnigate_rings.compare import Difference, compare
from scripts.omnigate_rings.corpus import collect

CLI = Path(__file__).resolve().parents[2] / "scripts/validate-omnigate-rings.py"


def test_comparison_is_sensitive():
    _data, expected = next(collect("C05"))
    for bad in ["result", "remove", "charge", "field"]:
        observed = deepcopy(expected)
        observed["kind"] = "report"
        step = observed["steps"][0]
        if bad == "result":
            step["accepted_results"] = 1
        elif bad == "remove":
            observed["steps"].pop()
        elif bad == "field":
            step["unexpected"] = "private marker"
        else:
            step["device"][0] += 1
        with pytest.raises(Difference) as error:
            compare(expected, observed)
        assert "private marker" not in str(error.value)


def test_exit_codes():
    for args, code in [
        (["--case", "C05", "--compare"], 0),
        (["--case", "missing"], 1),
        ([], 2),
    ]:
        assert (
            subprocess.run([sys.executable, str(CLI), *args], check=False).returncode
            == code
        )
    assert (
        subprocess.run(
            [sys.executable, str(CLI), "--case", "C05", "--compare"],
            env=dict(os.environ, PATH=""),
            check=False,
        ).returncode
        == 2
    )
