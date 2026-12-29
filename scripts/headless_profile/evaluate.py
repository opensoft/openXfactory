"""Serve the selected worker and tracking interpreters through the edition 1 CLI."""

import json
from pathlib import Path
import sys

if __package__ == "scripts.headless_profile":
    from ..factory_components import load
else:
    if not __package__:
        sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
    from factory_components import load


def engine(name):
    if name == "worker":
        load("openxmuscle")
        from openxmuscle import evaluate
        return evaluate
    if name == "tracking":
        load("openxmind")
        from openxmind import tracking
        return tracking
    raise ValueError("unknown table")


def decide(req):
    result = engine(req["table"]).decide(req)
    result.pop("trace", None)
    return result


def matches(row, values):
    return engine("tracking").matches(row, values)


def main():
    try:
        if len(sys.argv) != 1:
            raise ValueError("unexpected arguments")
        result = decide(decode(sys.stdin.buffer.read()))
        result.pop("trace", None)
        print(json.dumps(result))
        return 0
    except RuntimeError:
        print("invalid table", file=sys.stderr)
        return 1
    except (ImportError, OSError, KeyError, TypeError, ValueError, AttributeError):
        print("invalid request or missing table", file=sys.stderr)
        return 2


def decode(raw):
    # Route only by table. The selected reader strictly decodes the original
    # bytes, including duplicate fields and numbers, before any evaluation.
    table = json.loads(raw.decode("utf-8"))["table"]
    return engine(table).decode(raw)


def export(name, destination):
    """Install one self-contained, pinned interpreter and its table into a new directory."""
    import inspect
    import shutil

    source = Path(engine(name).__file__)
    target = Path(destination)
    target.mkdir()
    (target / "data").mkdir()
    table = source.parent / "data" / (name + ".json")
    shutil.copyfile(table, target / "data" / table.name)
    # Reuse the same CLI for the exported source. It needs only the standard library.
    with (target / "evaluate.py").open("xb") as program:
        program.write(source.read_bytes())
        program.write(b"\n\nimport sys\n\n")
        program.write(inspect.getsource(main).encode())
        program.write(b'\nif __name__ == "__main__":\n    raise SystemExit(main())\n')


if __name__ == "__main__":
    if len(sys.argv) == 4 and sys.argv[1] == "--export":
        export(*sys.argv[2:])
    else:
        raise SystemExit(main())
