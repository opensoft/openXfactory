#!/usr/bin/env python3
"""Compare committed factory snapshots before an OpenSpec upgrade."""
from pathlib import Path
import sys

if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
    from scripts.migration_assurance.command import main

    raise SystemExit(main())
