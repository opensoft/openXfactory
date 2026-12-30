"""Compatibility imports for the reader owned by xMuscle's selected Foundry."""

from importlib import import_module
import sys

if __name__ == "omnigate_rings":
    from factory_components import load
else:
    from ..factory_components import load

load("openxfoundry")
for _name in (
    "attempts", "availability", "budgets", "compare", "controls", "corpus",
    "decisions", "intake", "loader", "membership", "participation", "reader",
    "replay", "reporting", "reservations", "rings", "selections", "setup", "state",
):
    _module = import_module("openxfoundry." + _name)
    globals()[_name] = sys.modules[__name__ + "." + _name] = _module
