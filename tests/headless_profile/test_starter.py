from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[2]


def start(path, *args):
    return subprocess.run(
        [
            sys.executable,
            ROOT / "scripts/apply-domain-starter.py",
            path,
            "--headless-profile",
            *args,
        ],
        capture_output=True,
        text=True,
        timeout=20,
    )


def test_explicit_scaffolding(tmp_path):
    target = tmp_path / "sample"
    assert start(target, "--dry-run").returncode == 0
    assert not target.exists()
    assert start(target).returncode == 0
    folder = target / "headless"
    assert not (folder / "declaration.json").exists()
    assert (folder / "inventory.example.json").is_file()
    overlay = folder / "overlay.json"
    overlay.write_text('{"owner":"local"}')
    before = {p.name: p.read_bytes() for p in folder.iterdir()}
    assert start(target).returncode == 0
    assert before == {p.name: p.read_bytes() for p in folder.iterdir()}
    assert overlay.read_text() == '{"owner":"local"}'
    (folder / "profile.md").unlink()
    assert start(target).returncode == 0 and (folder / "profile.md").is_file()
    assert overlay.read_text() == '{"owner":"local"}'


def test_no_required_mode(tmp_path):
    assert start(tmp_path, "--required-edition").returncode != 0
    assert not list(tmp_path.iterdir())
    (tmp_path / "headless").symlink_to(tmp_path, target_is_directory=True)
    assert start(tmp_path).returncode != 0
