"""Check static profile inputs without connecting to any domain."""

import argparse
import json
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("--declaration", type=Path, required=True)
    parser.add_argument("--inventory", type=Path, required=True)
    parser.add_argument("--json", action="store_true", required=True)
    args = parser.parse_args()
    try:
        from headless_profile.document import Finding, load_pair

        from headless_profile.validation import validate

        declaration, inventory = load_pair(args.declaration, args.inventory)
        validate(declaration, inventory)
    except (OSError, ImportError):
        print(json.dumps(dict(status="blocked", reason="missing-input-or-dependency")))
        return 2
    except (ValueError, RecursionError) as exc:
        reason = str(exc) if isinstance(exc, Finding) else "invalid-document"
        print(json.dumps(dict(status="fail", reason=reason)))
        return 1
    print(json.dumps(dict(status="pass", scope="offline")))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
