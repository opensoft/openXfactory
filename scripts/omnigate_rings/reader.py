from .decisions import Engine
from .loader import check
from .state import record


def run(data):
    check("input", data)
    engine = Engine(data["initial"])
    return record(
        "report",
        case=data["case"],
        variant=data["variant"],
        steps=[engine.apply(e) for e in data["events"]],
    )
