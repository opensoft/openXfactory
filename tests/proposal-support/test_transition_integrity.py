"""Exercise packet preflight and conflict recovery with actual staging moves."""

import importlib.util
import os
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
        for options, expected in (({}, b"origin:"), ({"extension_origin": True}, b"x-origin:")):
            with self.subTest(key=expected):
                self._check_concurrent_packet_edit(options, expected)

    def _check_concurrent_packet_edit(self, options, expected):
        with TemporaryDirectory() as td:
            self.fixture(Path(td))
            self.packet.write_bytes(SCHEMA)
            render = support._render_origin_packet

            def edit(*args, **kwargs):
                result = render(*args, **kwargs)
                self.assertTrue(result.startswith(SCHEMA + expected))
                self.packet.write_bytes(SCHEMA + RELATED)
                return result

            with patch.object(support, "_render_origin_packet", side_effect=edit):
                with self.assertRaisesRegex(support.SupportError, "metadata changed"):
                    support.write_origin_block(
                        self.change, support.read_packet(STAGED.decode())["origin"],
                        "2026-07-09", **options)
            self.assertEqual(self.packet.read_bytes(), SCHEMA + RELATED)
            self.assertFalse((self.change / ".openspec.yaml.lock").exists())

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

    def test_replacement_on_either_side_of_the_atomic_source_claim_survives(self):
        for when in ("before", "after"):
            with self.subTest(when=when), TemporaryDirectory() as td:
                self.fixture(Path(td))
                source = self.source / "a.md"
                replacement = self.root / "saved"
                replacement.write_bytes(b"editor replacement")
                rename = os.rename

                def save(src, dst):
                    if src == source and when == "before":
                        replacement.replace(source)
                    rename(src, dst)
                    if src == source and when == "after":
                        replacement.replace(source)

                with patch.object(os, "rename", side_effect=save):
                    with self.assertRaises(support.SupportError):
                        self.transition()
                self.assertEqual(self.staging_bytes(), {**self.original, source: b"editor replacement"})
                self.assertFalse(self.packet.exists())
                self.assertFalse((self.support / "manifest.yaml").exists())
                if when == "after":
                    self.assertEqual((self.support / "source-snapshots/a.md").read_bytes(),
                                     self.original[source])

    def test_open_editor_write_during_a_later_move_restores_its_edited_inode(self):
        with TemporaryDirectory() as td:
            self.fixture(Path(td))
            source = self.source / "a.md"
            move = support.move_file
            with source.open("ab") as editor:
                def update(src, dst):
                    move(src, dst)
                    if src.name == "b.md":
                        editor.write(b"new bytes\n")
                        editor.flush()
                        snapshot = self.support / "source-snapshots/a.md"
                        self.assertEqual(snapshot.read_bytes(), self.original[source])

                with patch.object(support, "move_file", side_effect=update):
                    with self.assertRaisesRegex(support.SupportError, "staging source changed"):
                        self.transition()
            self.assertEqual(source.read_bytes(), self.original[source] + b"new bytes\n")
            self.assertFalse(self.packet.exists())
            self.assertFalse(self.support.exists())

    def test_save_through_open_handle_during_last_output_hash_restores_saved_text(self):
        with TemporaryDirectory() as td:
            self.fixture(Path(td))
            source = self.source / "a.md"
            self.packet.write_bytes(SCHEMA)
            digest = support.sha256_file
            with source.open("ab", buffering=0) as editor:
                def save(path):
                    if path == self.support / "nested/b.md":
                        editor.write(b"new work\n")
                    return digest(path)

                with patch.object(support, "sha256_file", side_effect=save):
                    with self.assertRaisesRegex(support.SupportError, "staging source changed"):
                        self.transition()
            self.assertEqual(self.staging_bytes(),
                             {**self.original, source: self.original[source] + b"new work\n"})
            self.assertEqual(self.packet.read_bytes(), SCHEMA)
            self.assertFalse(self.support.exists())

    @unittest.skipUnless(sys.platform.startswith("linux"), "Linux no-replace fallback")
    def test_without_hard_links_publish_complete_independent_files_and_refuse_collisions(self):
        for collision in (False, True):
            with self.subTest(collision=collision), TemporaryDirectory() as td:
                self.fixture(Path(td))
                source = self.source / "a.md"
                source.chmod(0o750)
                snapshot = self.support / "source-snapshots/a.md"

                def no_links(src, dst, **kwargs):
                    if dst == snapshot and collision:
                        snapshot.write_bytes(b"new work")
                    raise OSError("hard links unavailable")

                with source.open("ab") as editor, patch.object(os, "link", side_effect=no_links):
                    if collision:
                        with self.assertRaises(support.SupportError):
                            self.transition()
                        self.assertEqual(snapshot.read_bytes(), b"new work")
                        self.assertEqual(self.staging_bytes(), self.original)
                        continue
                    self.transition()
                    editor.write(b"later edit")
                self.assertEqual(snapshot.read_bytes(), self.original[source])
                self.assertEqual(snapshot.stat().st_mode & 0o777, 0o750)
                self.assertEqual(support.verify_active_support(self.change), [])

    def test_check_all_published_hashes_before_committing_the_packet(self):
        for relative in ("a.md", "source-snapshots/a.md", "manifest.yaml"):
            with self.subTest(relative=relative), TemporaryDirectory() as td:
                self.fixture(Path(td))
                self.packet.write_bytes(SCHEMA)
                output = self.support / relative
                publish = support._publish_private

                def edit(temp, path):
                    publish(temp, path)
                    if path == self.packet:
                        output.write_bytes(b"concurrent edit")

                with patch.object(support, "_publish_private", side_effect=edit):
                    with self.assertRaises(support.SupportError):
                        self.transition()
                self.assertEqual(output.read_bytes(), b"concurrent edit")
                self.assertEqual(self.packet.read_bytes(), SCHEMA)
                self.assertEqual(self.staging_bytes(), self.original)

    def test_last_hash_cannot_hide_a_change_to_an_earlier_output(self):
        for relative in ("source-snapshots/a.md", "a.md", "manifest.yaml"):
            with self.subTest(relative=relative), TemporaryDirectory() as td:
                self.fixture(Path(td))
                self.packet.write_bytes(SCHEMA)
                earlier = self.support / relative
                digest = support.sha256_file

                def save(path):
                    if path == self.support / "nested/b.md":
                        earlier.write_bytes(b"editor save\n")
                    return digest(path)

                with patch.object(support, "sha256_file", side_effect=save):
                    with self.assertRaisesRegex(support.SupportError, "support file changed"):
                        self.transition()
                self.assertEqual(earlier.read_bytes(), b"editor save\n")
                self.assertEqual(self.staging_bytes(), self.original)
                self.assertEqual(self.packet.read_bytes(), SCHEMA)

    def test_snapshot_save_during_source_recheck_or_retirement_keeps_both_versions(self):
        for phase in ("staging source changed", "original changed during cleanup"):
            with self.subTest(phase=phase), TemporaryDirectory() as td:
                self.fixture(Path(td))
                snapshot = self.support / "source-snapshots/a.md"
                source = self.source / "a.md"
                check = support._check_contents

                def save(path, data, reason):
                    if reason == phase and path.parent.parent == self.source / "nested":
                        snapshot.write_bytes(b"new snapshot")
                    check(path, data, reason)

                with patch.object(support, "_check_contents", side_effect=save):
                    with self.assertRaises(support.SupportError) as failure:
                        self.transition()
                self.assertEqual(snapshot.read_bytes(), b"new snapshot")
                if phase == "staging source changed":
                    self.assertIn("support file changed", str(failure.exception))
                    self.assertEqual(self.staging_bytes(), self.original)
                    self.assertFalse(self.packet.exists())
                else:
                    self.assertIn("publication committed", str(failure.exception))
                    recovered, = self.source.glob(".transition-*/original")
                    self.assertIn(str(recovered), str(failure.exception))
                    self.assertEqual(recovered.read_bytes(), self.original[source])

    def test_replacing_a_checked_snapshot_with_equal_bytes_preserves_the_new_inode(self):
        with TemporaryDirectory() as td:
            self.fixture(Path(td))
            snapshot = self.support / "source-snapshots/a.md"
            replacement = self.root / "editor-save"
            replacement.write_bytes(self.original[self.source / "a.md"])
            owner = replacement.stat()
            digest = support.sha256_file

            def save(path):
                if path == self.support / "nested/b.md":
                    replacement.replace(snapshot)
                return digest(path)

            with patch.object(support, "sha256_file", side_effect=save):
                with self.assertRaisesRegex(support.SupportError, "support file changed"):
                    self.transition()
            self.assertTrue(os.path.samestat(owner, snapshot.stat()))
            self.assertEqual(self.staging_bytes(), self.original)
            self.assertFalse(self.packet.exists())

    def test_partial_move_rechecks_live_header_alongside_the_moved_snapshot(self):
        for selected in ("nested/b.md", "a.md"):
            with self.subTest(selected=selected), TemporaryDirectory() as td:
                self.fixture(Path(td))
                remaining = self.source / ("a.md" if selected == "nested/b.md" else "other.md")
                if not remaining.exists():
                    remaining.write_bytes(b"Status: staged\n")
                edit = b"Staging ID: fixture:staging:changed\n"
                digest = support.sha256_file

                def save(path):
                    if path == self.support / selected:
                        remaining.write_bytes(edit)
                    return digest(path)

                with patch.object(support, "sha256_file", side_effect=save):
                    with self.assertRaisesRegex(support.SupportError, "staging ID"):
                        support.transition(
                            self.root, "add-test", "ideation/staging/topic", [selected],
                            None, "2026-07-09", False, True)
                self.assertEqual(self.staging_bytes(), {**self.original, remaining: edit})
                self.assertFalse(self.packet.exists())
                self.assertFalse(self.support.exists())

    def test_late_packet_append_before_claim_or_through_an_existing_handle(self):
        for when in ("before claim", "open handle", "public append"):
            with self.subTest(when=when), TemporaryDirectory() as td:
                self.fixture(Path(td))
                self.packet.write_bytes(SCHEMA)
                rename = os.rename
                publish = support._publish_private
                with self.packet.open("ab", buffering=0) as editor:
                    def claim(src, dst):
                        if src == self.packet and when == "before claim":
                            editor.write(b"x-" + STAGED)
                        rename(src, dst)

                    def late_save(temp, path):
                        publish(temp, path)
                        if path == self.packet and path.read_bytes() == SCHEMA + STAGED:
                            if when == "open handle":
                                editor.write(b"x-" + STAGED)
                            if when == "public append":
                                with path.open("ab") as current:
                                    current.write(b"x-" + STAGED)

                    with patch.object(os, "rename", side_effect=claim), \
                            patch.object(support, "_publish_private", side_effect=late_save):
                        with self.assertRaises(support.SupportError):
                            self.transition()
                self.assertEqual(self.packet.read_bytes(), SCHEMA + b"x-" + STAGED)
                self.assertEqual(self.staging_bytes(), self.original)
                self.assertFalse(self.support.exists())
                self.assertFalse(list(self.root.rglob(".transition-*")))

    def test_rollback_keeps_the_separator_for_a_concurrent_append(self):
        for ending in (b"", b"\n", b"\r\n"):
            with self.subTest(ending=ending), TemporaryDirectory() as td:
                self.fixture(Path(td))
                self.packet.write_bytes(SCHEMA.rstrip() + ending)
                publish = support._publish_private

                def append(temp, path):
                    publish(temp, path)
                    if path == self.packet and path.read_bytes().endswith(STAGED):
                        with path.open("ab") as current:
                            current.write(RELATED)

                with patch.object(support, "_publish_private", side_effect=append):
                    with self.assertRaisesRegex(support.SupportError, "metadata changed"):
                        self.transition()
                self.assertEqual(self.packet.read_bytes(),
                                 SCHEMA.rstrip() + (ending or b"\n") + RELATED)
                self.assertEqual(support.read_packet(self.packet.read_text())["related"],
                                 ["concurrent"])
                self.assertEqual(self.staging_bytes(), self.original)
                self.assertFalse(self.support.exists())

    def test_partial_replay_precedes_the_final_packet_check(self):
        for action in ("append", "replace"):
            with self.subTest(action=action), TemporaryDirectory() as td:
                self.fixture(Path(td))
                self.packet.write_bytes(SCHEMA)
                verify = support.verified_staging_id

                def edit(*args, **kwargs):
                    if action == "append":
                        with self.packet.open("ab") as stream:
                            stream.write(b"x-" + STAGED)
                    else:
                        self.packet.write_bytes(SCHEMA + RELATED)
                    return verify(*args, **kwargs)

                reason = ("both origin and x-origin" if action == "append"
                          else "metadata changed")
                with patch.object(support, "verified_staging_id", side_effect=edit):
                    with self.assertRaisesRegex(support.SupportError, reason):
                        support.transition(self.root, "add-test", "ideation/staging/topic",
                                           ["nested/b.md"], None, "2026-07-09", False, True)
                expected = b"x-" + STAGED if action == "append" else RELATED
                self.assertEqual(self.packet.read_bytes(), SCHEMA + expected)
                self.assertEqual(self.staging_bytes(), self.original)
                self.assertFalse(self.support.exists())

    def test_package_refuses_inconsistent_partial_evidence_before_removal(self):
        for live in (True, False):
            with self.subTest(live=live), TemporaryDirectory() as td:
                self.fixture(Path(td))
                self.packet.write_bytes(SCHEMA)
                manifest = support.transition(self.root, "add-test", "ideation/staging/topic",
                                              ["nested/b.md"], None, "2026-07-09", False, True)
                manifest["files"][0]["source_path"] = "ideation/staging/other/nested/b.md"
                target = self.support / "manifest.yaml"
                target.write_text(support.manifest_text(manifest))
                if not live:
                    self.source.rename(self.source.with_name("moved"))
                original = {p: p.read_bytes() for p in self.support.rglob("*") if p.is_file()}
                for apply in (False, True):
                    with self.assertRaisesRegex(support.SupportError, "Inconsistent staging"):
                        support.package(self.root, "add-test", "2026-07-09", False, False, apply)
                    self.assertEqual({p: p.read_bytes() for p in original}, original)
                    self.assertFalse(support.has_packaged_support(self.change))

    def test_packaged_partial_move_cannot_be_overwritten_by_a_second_move(self):
        with TemporaryDirectory() as td:
            self.fixture(Path(td))
            self.packet.write_bytes(SCHEMA)
            support.transition(self.root, "add-test", "ideation/staging/topic",
                               ["nested/b.md"], None, "2026-07-09", False, True)
            support.package(self.root, "add-test", "2026-07-09", False, False, True)
            saved = {p: p.read_bytes() for p in self.change.glob("supporting-docs.*")}
            remaining = self.staging_bytes()
            self.assertEqual(len(saved), 2)
            for apply in (False, True):
                with self.assertRaisesRegex(support.SupportError, "packaged support"):
                    self.transition(apply)
                self.assertFalse(self.support.exists())
                self.assertEqual(self.staging_bytes(), remaining)
            # Older writers could leave both representations in the same packet.
            self.support.mkdir()
            for apply in (False, True):
                with self.assertRaisesRegex(support.SupportError, "packaged support"):
                    support.package(self.root, "add-test", "2026-07-10", False, False, apply)
                self.assertTrue(self.support.is_dir())
                self.assertEqual({p: p.read_bytes() for p in saved}, saved)

    def test_cleanup_failure_never_reverts_only_part_of_a_committed_transition(self):
        for fault in ("prior packet", "lock", "second source"):
            with self.subTest(fault=fault), TemporaryDirectory() as td:
                self.fixture(Path(td))
                self.packet.write_bytes(SCHEMA)
                unlink = Path.unlink
                remove = support._remove_generated

                def refuse_unlink(path, *args, **kwargs):
                    if path.name == "original":
                        if fault == "prior packet" and path.read_bytes() == SCHEMA:
                            raise PermissionError(fault)
                        if fault == "second source" and path.parent.parent == self.source / "nested":
                            raise PermissionError(fault)
                    unlink(path, *args, **kwargs)

                def refuse_lock(path, *args):
                    if fault == "lock" and path.name == ".openspec.yaml.lock":
                        raise PermissionError(fault)
                    remove(path, *args)

                with patch.object(Path, "unlink", refuse_unlink), \
                        patch.object(support, "_remove_generated", side_effect=refuse_lock):
                    with self.assertRaisesRegex(support.SupportError,
                                                "publication committed.*" + fault):
                        self.transition()
                self.assertEqual(self.packet.read_bytes(), SCHEMA + STAGED)
                self.assertEqual(support.verify_active_support(self.change), [])
                for source in self.original:
                    self.assertFalse(source.exists())
                self.assertEqual((self.change / ".openspec.yaml.lock").exists(), fault == "lock")
                if fault == "second source":
                    recovered, = (self.source / "nested").glob(".transition-*/original")
                    self.assertEqual(recovered.read_bytes(), self.original[self.source / "nested/b.md"])
                else:
                    self.assertFalse(self.source.exists())
                    (self.change.parent / "archive").mkdir()
                    self.assertEqual(support.verify(self.root, "add-test"), [])

    @unittest.skipUnless(os.name == "posix", "writes to an open unlinked inode")
    def test_late_save_at_cleanup_is_recoverable_after_publication(self):
        for phase in ("before cleanup", "during unlink"):
            with self.subTest(phase=phase), TemporaryDirectory() as td:
                self.fixture(Path(td))
                source = self.source / "a.md"
                unlink = Path.unlink
                with source.open("ab", buffering=0) as editor:
                    def save(path, *args, **kwargs):
                        parent = self.source / "nested" if phase == "before cleanup" else self.source
                        if path.name == "original" and path.parent.parent == parent:
                            editor.write(b"late edit\n")
                        unlink(path, *args, **kwargs)

                    with patch.object(Path, "unlink", save):
                        with self.assertRaisesRegex(support.SupportError,
                                                    "publication committed") as failure:
                            self.transition()
                recovered, = self.source.glob(".transition-*/original")
                self.assertIn(str(recovered), str(failure.exception))
                self.assertEqual(recovered.read_bytes(), self.original[source] + b"late edit\n")
                self.assertEqual(support.verify_active_support(self.change), [])
                self.assertTrue(self.packet.read_bytes().endswith(STAGED))

    def test_short_write_is_never_published_and_can_be_retried(self):
        for prefix, before in ((b"{", None), (SCHEMA, SCHEMA), (b"schema:", None)):
            with self.subTest(prefix=prefix), TemporaryDirectory() as td:
                self.fixture(Path(td))
                if before:
                    self.packet.write_bytes(before)
                real_open = Path.open

                def short_open(path, mode="r", *args, **kwargs):
                    stream = real_open(path, mode, *args, **kwargs)
                    if mode == "xb" and path.name == "output":
                        write = stream.write
                        stream.write = lambda data: write(
                            data[:len(data) // 2] if data.startswith(prefix) else data)
                    return stream

                with patch.object(Path, "open", short_open):
                    with self.assertRaisesRegex(support.SupportError, "short write"):
                        self.transition()
                self.assertEqual(self.packet.read_bytes() if self.packet.exists() else None,
                                 before)
                self.assertEqual(self.staging_bytes(), self.original)
                self.assertFalse(self.support.exists())
                self.assertFalse(list(self.root.rglob(".transition-*")))
                self.transition()
                self.assertEqual(support.verify_active_support(self.change), [])

    def test_existing_packet_and_support_keep_their_modes(self):
        with TemporaryDirectory() as td:
            self.fixture(Path(td))
            self.packet.write_bytes(SCHEMA)
            self.packet.chmod(0o640)
            source = self.source / "a.md"
            source.chmod(0o750)
            packet_mode = self.packet.stat().st_mode
            document_mode = source.stat().st_mode
            self.transition()
            self.assertEqual(self.packet.stat().st_mode, packet_mode)
            self.assertEqual((self.support / "a.md").stat().st_mode, document_mode)
            self.assertEqual((self.support / "source-snapshots/a.md").stat().st_mode,
                             document_mode)

    def test_rollback_after_source_recreation_never_links_across_volumes(self):
        with TemporaryDirectory() as td:
            self.fixture(Path(td))
            source = self.source / "a.md"
            snapshot = self.support / "source-snapshots/a.md"
            publish = support._publish_private

            def same_volume(temp, dest):
                self.assertEqual(temp.parent.parent, dest.parent)
                publish(temp, dest)

            with patch.object(support, "_publish_private", side_effect=same_volume):
                self.interrupt(lambda: source.write_bytes(b"editor replacement"))
            self.assertEqual(source.read_bytes(), b"editor replacement")
            self.assertEqual(snapshot.read_bytes(), self.original[source])
            self.assertFalse(list(self.root.rglob(".transition-*")))
