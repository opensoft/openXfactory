"""Run the repository's pinned validator and attest only normal returns."""
from __future__ import annotations

import importlib.util
import json
from pathlib import Path
import sys


def _load_verifier():
    # Same trusted source as the installer. Neither the target repo nor an
    # operator-selected path supplies the code used to interpret the pin.
    source = Path(__file__).resolve().parents[1] / "validate-openspec-cli-pin.py"
    spec = importlib.util.spec_from_file_location("openspec_cli_pin_verifier", source)
    if spec is None or spec.loader is None:
        raise ImportError(f"Cannot load {source}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


verifier = _load_verifier()


def completion(repo: Path, code: int) -> str:
    """The disposable repository path identifies just this validation run."""
    return json.dumps({"shared_gate": code, "repo": str(repo.resolve())}, sort_keys=True)


if __name__ == "__main__":
    # A traceback, signal or early SystemExit cannot produce this final record.
    result = verifier.main(sys.argv[1:])
    if type(result) is not int or result not in (0, 1, 2):
        raise ValueError("Unexpected pinned validation result")
    print(completion(Path.cwd(), result), flush=True)
    raise SystemExit(result)
