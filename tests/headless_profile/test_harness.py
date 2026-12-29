from pathlib import Path
import runpy
import pytest

lane = runpy.run_path(str(Path(__file__).with_name("harness.py")))


@pytest.mark.parametrize("model", ["flat", "nested"])
def test_disposable(model):
    target = lane["target"]
    with pytest.raises(KeyboardInterrupt):
        with target(model) as app:
            assert not (app.directory / "ui").exists()
            assert app.call(path="/v1/list")["status"] == "deny"
            grant = app.call(enroll="client")
            other = app.call(enroll="client")
            assert grant["token"] != other["token"]
            result = app.call(path="/v1/list", token=grant["token"])
            assert result["status"] == "ok"
            assert list(result["items"][0]) == (["id"] if model == "flat" else ["resource"])
            first = app.pid
            app.restart()
            assert app.pid != first
            assert app.call(path="/v1/list", token=grant["token"])["status"] == "deny"
            raise KeyboardInterrupt()
    assert not app.directory.exists() and app.process.poll() is not None


def test_reject_out_of_lane():
    for name in ["managed", "https://example.invalid", "redirect"]:
        with pytest.raises(ValueError):
            with lane["target"](name):
                pytest.fail("invalid target started")
