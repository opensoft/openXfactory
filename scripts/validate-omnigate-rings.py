#!/usr/bin/env python3
"""Run the offline candidate, independently checking every expected observation."""

import argparse
import json
import sys



def main():
    parser = argparse.ArgumentParser(description=__doc__)
    select = parser.add_mutually_exclusive_group(required=True)
    select.add_argument("--all", action="store_true")
    select.add_argument("--case")
    parser.add_argument("--compare", action="store_true")
    args = parser.parse_args()
    try:
        from omnigate_rings.compare import Difference, evaluate
        from omnigate_rings.loader import Invalid
    except ImportError as exc:
        print(str(exc), file=sys.stderr)
        return 2
    try:
        print(json.dumps(evaluate(args.case, args.compare), sort_keys=True))
    except Difference as exc:
        print(str(exc), file=sys.stderr)
        return 1
    except (Invalid, OSError, ValueError) as exc:
        print(
            "Conformance input or reader unavailable",
            type(exc).__name__,
            file=sys.stderr,
        )
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
