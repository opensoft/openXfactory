"""Run the provisional isolated headless profile."""

try:
    from headless_profile.suite import main
except ImportError:
    raise SystemExit(2) from None

if __name__ == "__main__":
    raise SystemExit(main())
