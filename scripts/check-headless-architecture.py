"""Run the provisional isolated headless profile."""

import json

try:
    from headless_profile.suite import main
except ImportError:
    if __name__ != "__main__":
        raise
    print(json.dumps({"status": "blocked", "reason": "invalid-or-unavailable-lane"}))
    raise SystemExit(2) from None

if __name__ == "__main__":
    raise SystemExit(main())
