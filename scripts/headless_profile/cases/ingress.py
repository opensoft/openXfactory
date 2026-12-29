from ..document import require


def presentation(directory):
    # This fixture ships one immutable presentation asset and no executable client code.
    return (
        list(directory.iterdir()) == [directory / "index.html"]
        and not (directory / "index.html").is_symlink()
        and (directory / "index.html").read_text() == "synthetic client"
    )


def c01(s):
    s.app.assets(True)
    client = s.app.directory / "ui"
    s.expect(presentation(client), "presentation")
    (client / "worker.py").write_text("provider()")
    s.expect(not presentation(client), "dependency")
    (client / "worker.py").unlink()
    s.expect(s.call("/provider/send")["status"] == "unknown" and not s.provider.effects, "provider")


def c02(s):
    trusted = s.enroll(callback=True)
    for restore in (False, True, False):
        s.app.assets(restore)
        for path in ("/private/callback", "/private/return"):
            require(s.call(path, trusted)["status"] == "callback", "callback")
            require(s.call(path)["status"] == "deny", "callback-scope")
        require(s.call("/v1/unknown")["status"] == "unknown", "api-precedence")
        require(
            s.call("/client/home")["status"] == ("static" if restore else "missing"), "fallback"
        )
    s.expect(s.provider.count() == (0, 0), "no-effects")


EXPECTED = {
    "C01": (
        "presentation",
        "dependency",
        "provider",
    ),
    "C02": ("no-effects",),
}

SCENARIOS = {"C01": c01, "C02": c02}


def run(s, case_id):
    SCENARIOS[case_id](s)
