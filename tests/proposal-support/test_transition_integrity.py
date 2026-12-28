"""Exercise packet preflight and conflict recovery with actual staging moves."""

import importlib.util
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch


SCRIPT = Path(__file__).resolve().parents[2] / "scripts/proposal-support.py"
spec = importlib.util.spec_from_file_location("proposal_transition", SCRIPT)
support = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = support
spec.loader.exec_module(support)

SCHEMA = b"schema: spec-driven\r\n"
STAGED = (b"origin:\n  kind: staged\n  id: fixture:staging:topic\n"
          b"  path: ideation/staging/topic\n")
RELATED = b"related: [concurrent]\n"


class TransitionIntegrityTests(unittest.TestCase):
    def fixture(self, root):
        self.root = root
        self.change = root / "openspec/changes/add-test"
        self.change.mkdir(parents=True)
        self.packet = self.change / ".openspec.yaml"
        self.support = self.change / "supporting-docs"
        self.source = root / "ideation/staging/topic"
        (self.source / "nested").mkdir(parents=True)
        (self.source / "a.md").write_bytes(
            b"Status: staged\r\nStaging ID: fixture:staging:topic\r\n")
        (self.source / "nested/b.md").write_bytes(b"Status: record\n")
        self.original = self.staging_bytes()

    def staging_bytes(self):
        return {path: path.read_bytes() for path in self.source.rglob("*") if path.is_file()}

    def transition(self, apply=True):
        return support.transition(
            self.root, "add-test", "ideation/staging/topic", [], None,
            "2026-07-09", False, apply)

    def interrupt(self, edit):
        move = support.move_file

        def move_and_edit(src, dest):
            move(src, dest)
            if src.name == "a.md":
                edit()

        with patch.object(support, "move_file", side_effect=move_and_edit):
            with self.assertRaises(support.SupportError):
                self.transition()
        self.assertFalse((self.change / ".openspec.yaml.lock").exists())

    def test_metadata_changes_restore_staging_and_preserve_the_new_packet(self):
        for initial, edited in (
                (None, RELATED), (None, STAGED), (SCHEMA, None),
                (SCHEMA, SCHEMA + RELATED), (SCHEMA, SCHEMA + b"x-" + STAGED),
                (STAGED, STAGED + RELATED), (b"x-" + STAGED, STAGED)):
            with self.subTest(initial=initial, edited=edited), TemporaryDirectory() as td:
                self.fixture(Path(td))
                if initial is not None:
                    self.packet.write_bytes(initial)
                self.interrupt(lambda: self.packet.unlink() if edited is None
                               else self.packet.write_bytes(edited))
                self.assertEqual(self.packet.read_bytes() if self.packet.exists() else None,
                                 edited)
                self.assertEqual(self.staging_bytes(), self.original)
                self.assertFalse(self.support.exists())

    def test_refuse_nonregular_packet_before_any_move_or_origin_write(self):
        for kind in ("directory", "link", "dangling"):
            with self.subTest(kind=kind), TemporaryDirectory() as td:
                self.fixture(Path(td))
                target = self.root / "outside"
                if kind == "directory":
                    self.packet.mkdir()
                else:
                    if kind == "link":
                        target.write_bytes(SCHEMA)
                    self.packet.symlink_to(target)
                for apply in (False, True):
                    with self.assertRaises(support.SupportError):
                        self.transition(apply)
                with self.assertRaises(support.SupportError):
                    support.write_origin_block(self.change, {}, "2026-07-09")
                self.assertEqual(self.staging_bytes(), self.original)
                self.assertFalse(self.support.exists())
                self.assertEqual(target.read_bytes() if target.exists() else None,
                                 SCHEMA if kind == "link" else None)
                self.assertEqual(self.packet.is_symlink(), kind != "directory")

    def test_link_substitution_cannot_redirect_the_append(self):
        with TemporaryDirectory() as td:
            self.fixture(Path(td))
            self.packet.write_bytes(SCHEMA)
            target = self.root / "outside"
            target.write_bytes(SCHEMA)

            def substitute():
                self.packet.unlink()
                self.packet.symlink_to(target)

            self.interrupt(substitute)
            self.assertTrue(self.packet.is_symlink())
            self.assertEqual(target.read_bytes(), SCHEMA)
            self.assertEqual(self.staging_bytes(), self.original)
            self.assertFalse(self.support.exists())

    def test_rollback_never_replaces_a_recreated_source(self):
        with TemporaryDirectory() as td:
            self.fixture(Path(td))
            source = self.source / "a.md"

            def recreate():
                self.packet.write_bytes(RELATED)
                source.write_bytes(b"new work")

            self.interrupt(recreate)
            self.assertEqual(source.read_bytes(), b"new work")
            self.assertEqual((self.support / "source-snapshots/a.md").read_bytes(),
                             self.original[source])
            self.assertFalse((self.support / "manifest.yaml").exists())
            self.assertFalse((self.support / "a.md").exists())

    def test_rollback_preserves_preexisting_and_concurrent_support_work(self):
        with TemporaryDirectory() as td:
            self.fixture(Path(td))
            self.support.mkdir()
            (self.support / "notes").write_bytes(b"preexisting")
            commit = support._commit_origin_packet

            def edit_then_commit(*args):
                self.packet.write_bytes(STAGED)
                (self.support / "a.md").write_bytes(b"new work")
                commit(*args)

            with patch.object(support, "_commit_origin_packet", side_effect=edit_then_commit):
                with self.assertRaises(support.SupportError):
                    self.transition()
            self.assertEqual(self.staging_bytes(), self.original)
            self.assertEqual({p.name: p.read_bytes() for p in self.support.iterdir()},
                             {"notes": b"preexisting", "a.md": b"new work"})

    def test_success_keeps_predeclared_extension_and_original_bytes(self):
        with TemporaryDirectory() as td:
            self.fixture(Path(td))
            text = SCHEMA + b"x-" + STAGED + RELATED
            self.packet.write_bytes(text)
            self.transition()
            self.assertEqual(self.packet.read_bytes(), text)
            self.assertFalse(self.source.exists())
            self.assertEqual(support.verify_active_support(self.change), [])

    def test_rollback_preserves_an_edited_snapshot_and_restores_the_original(self):
        with TemporaryDirectory() as td:
            self.fixture(Path(td))
            snapshot = self.support / "source-snapshots/a.md"

            def edit():
                self.packet.write_bytes(STAGED)
                snapshot.write_bytes(b"concurrent edit")

            self.interrupt(edit)
            self.assertEqual(self.staging_bytes(), self.original)
            self.assertEqual(snapshot.read_bytes(), b"concurrent edit")
            self.assertFalse((self.support / "a.md").exists())
            self.assertFalse((self.support / "manifest.yaml").exists())

    def test_writer_rechecks_the_original_before_appending(self):
        with TemporaryDirectory() as td:
            self.fixture(Path(td))
            self.packet.write_bytes(SCHEMA)
            render = support._render_origin_packet

            def edit(*args):
                result = render(*args)
                self.packet.write_bytes(SCHEMA + RELATED)
                return result

            with patch.object(support, "_render_origin_packet", side_effect=edit):
                with self.assertRaisesRegex(support.SupportError, "metadata changed"):
                    support.write_origin_block(
                        self.change, support.read_packet(STAGED.decode())["origin"],
                        "2026-07-09")
            self.assertEqual(self.packet.read_bytes(), SCHEMA + RELATED)

    def test_another_writer_lock_is_preserved(self):
        with TemporaryDirectory() as td:
            self.fixture(Path(td))
            lock = self.change / ".openspec.yaml.lock"
            lock.write_bytes(b"other writer")
            with self.assertRaisesRegex(support.SupportError, "cannot lock"):
                self.transition()
            self.assertEqual(self.staging_bytes(), self.original)
            self.assertEqual(lock.read_bytes(), b"other writer")
            self.assertFalse(self.packet.exists())
            self.assertFalse(self.support.exists())

    def test_staging_edit_during_move_keeps_new_work_and_rolls_back_prior_moves(self):
        with TemporaryDirectory() as td:
            self.fixture(Path(td))
            later = self.source / "nested/b.md"
            self.interrupt(lambda: later.write_bytes(b"Status: record\nUpdated\n"))
            self.assertEqual(self.staging_bytes(),
                             {**self.original, later: b"Status: record\nUpdated\n"})
            self.assertFalse(self.packet.exists())
            self.assertFalse(self.support.exists())
