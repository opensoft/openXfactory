"""Compare a submitted report to the protected scope from this job."""

import argparse
import json
from pathlib import Path

from headless_profile.document import parse
from headless_profile.receipts import verify


def main():
    parser = argparse.ArgumentParser(allow_abbrev=False)
    parser.add_argument("--scope", type=Path, required=True)
    parser.add_argument("--report", type=Path, required=True)
    parser.add_argument("--json", action="store_true", required=True)
    args = parser.parse_args()
    try:
        result = verify(parse(args.scope.read_bytes()), parse(args.report.read_bytes()))
        with args.scope.with_suffix(".consumed").open("x") as marker:
            marker.write("consumed\n")
    except FileExistsError:
        print(json.dumps(dict(status="fail", reason="replayed-evidence")))
        return 1
    except OSError:
        print(json.dumps(dict(status="blocked", reason="missing-evidence")))
        return 2
    except (ValueError, RecursionError):
        print(json.dumps(dict(status="fail", reason="invalid-evidence")))
        return 1
    print(json.dumps(result))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
