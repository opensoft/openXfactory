import subprocess
import sys
from pathlib import Path

from .fixtures import paired, replay_cases
from .legacy import original_examples


def test_unchanged_behavior():
    paired(["X01", "X02"])
    assert original_examples() == ["fleet", "temp"]
    replay_cases("X01", "X02")
    root = Path(__file__).resolve().parents[2]
    for family in ("identity-brokering", "worker-enrollment"):
        subprocess.run(
            [
                sys.executable,
                str(root / "scripts" / f"validate-{family}.py"),
                "--strict",
            ],
            cwd=root,
            check=True,
        )
