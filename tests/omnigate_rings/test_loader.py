import pytest

from scripts.omnigate_rings.loader import Invalid, check, loads, read


def test_invalid_json_and_untrusted_paths(tmp_path):
    for text in [
        '{"x":0,"x":1}',
        "NaN",
        "1.2",
        "1e8",
        "9007199254740992",
        "-9007199254740992",
    ]:
        with pytest.raises(Invalid):
            loads(text)
    for name in ("../other", "https://example.invalid/schema", "missing"):
        with pytest.raises(Invalid):
            read(tmp_path, name)
    with pytest.raises(Invalid):
        check("unknown", {})
    (tmp_path / "self").symlink_to(tmp_path)
    with pytest.raises(Invalid):
        read(tmp_path, "self/asset")
