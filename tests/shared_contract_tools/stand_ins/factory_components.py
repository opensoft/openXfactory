"""Stand-in for `scripts/factory_components.py` in the run-alone test.

The real file checks that a component checkout matches its gitlink before it
loads the component's package. Inside the component that lookup is not needed,
so the run-alone test puts this file in its place. It only finds the package in
the copied component and loads it.
"""

from importlib import import_module
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
MOUNTS = {"openxmind": "components/openXmind"}


class ComponentError(ImportError):
    """A required component is missing."""


def load(name):
    """Import the component's package from its copied `code/src` folder."""
    source = ROOT / MOUNTS.get(name, "?") / "code" / "src"
    if not (source / name / "__init__.py").is_file():
        raise ComponentError(f"Missing package {name}")
    sys.path.insert(0, str(source))
    return import_module(name)
