"""Approval evidence and operation semantics must survive a CLI migration."""

import json
import os
from pathlib import Path
import shutil

import pytest

from scripts.migration_assurance import command, inventory


CANON = "openspec/specs/access/spec.md"
PACKET = "openspec/changes/change-access/"
META = PACKET + ".openspec.yaml"
PROPOSAL = PACKET + "proposal.md"
TASKS = PACKET + "tasks.md"
DELTA = PACKET + "specs/access/spec.md"
BODY = ("### Requirement: Access\nThe service SHALL verify access.\n"
        "#### Scenario: Check access\n- **WHEN** denied\n- **THEN** stop\n")
DRAFT = "---\nStatus: draft\n---\n"
ORIGIN = ("origin:\n  kind: ad_hoc\n  id: example:adhoc:access\n  reason: Update policy\n"
          "  proposed_by: Author\n  proposed_on: 2026-11-12\n")
EXT = "x-" + ORIGIN
APPROVED = EXT + "  approved_by: Reviewer\n  approved_on: 2026-11-13\n"


def compare(tmp_path, baseline, changes):
    def write(root, content):
        files = {}
        for path, text in content.items():
            target = root / path
            target.parent.mkdir(parents=True, exist_ok=True)
            data = text.encode()
            target.write_bytes(data)
            files[path] = {"mode": "100644", "sha256": inventory.digest(data)}
        return {"files": files}

    baseline = {CANON: "## Requirements\n" + BODY, **baseline}
    left, right = tmp_path / "left", tmp_path / "right"
    return inventory.compare(write(left, baseline), write(right, baseline | changes), left, right)


@pytest.mark.parametrize("path, body", [
    (TASKS, "- [x] recorded\n- [ ] follow-up\n"),
    (DELTA, "## ADDED Requirements\n" + BODY),
    (CANON, "## Requirements\n" + BODY),
])
def test_removing_ratification_blocks_even_when_tasks_and_trace_match(tmp_path, path, body):
    # Reduced from the connectivity checklist and Headscale delta, so the
    # regression survives those packets moving to the archive.
    header = "# Access\n\nStatus: ratified\n"
    citation = "Ratified: 2026-11-14 by Reviewer. [Ratification record](review/record.md)\n"
    old = header + citation + "\n" + body
    new = header + "\n" + body
    result = compare(tmp_path, {path: old, PROPOSAL: header}, {path: new})
    assert all(row["status"] == "unchanged" for row in result["trace"])
    assert inventory.tasks(old) == inventory.tasks(new)
    assert any(p == path and "approval evidence" in msg for p, msg in result["blocks"])


@pytest.mark.parametrize("field", ["Reviewer", "2026-11-14", "review/record.md"])
def test_wrapped_approval_fields_are_protected(tmp_path, field):
    old = ("Status: ratified\nRatified by: Reviewer\n"
           "on 2026-11-14 through [the record](review/record.md)\n\n- [x] task\n")
    assert compare(tmp_path, {TASKS: old}, {TASKS: old.replace(field, "other")})["blocks"]


def test_unrelated_edits_outside_approval_are_reviewed(tmp_path):
    old = "Approved by: Reviewer\n\n## Notes\nDetails\n- [x] task\n"
    result = compare(tmp_path, {TASKS: old}, {TASKS: old.replace("Details", "Reworded")})
    assert result["review"] and not result["blocks"]


@pytest.mark.parametrize("prior, reason", [
    ({}, "no metadata"), ({META: ""}, "Invalid packet"), ({META: "# empty\n"}, "Invalid packet"),
])
def test_existing_drafts_need_readable_baseline_metadata(tmp_path, prior, reason):
    result = compare(tmp_path, {PROPOSAL: DRAFT, **prior}, {META: APPROVED})
    assert any(p == META and reason in msg for p, msg in result["blocks"])


@pytest.mark.parametrize("proof", [{META: APPROVED}, {TASKS: "Approved by: Reviewer\n- [ ] task\n"}])
def test_new_draft_cannot_assert_approval(tmp_path, proof):
    assert compare(tmp_path, {}, {PROPOSAL: DRAFT, META: EXT, **proof})["blocks"]


def test_wholly_new_draft_can_declare_unapproved_provenance(tmp_path):
    result = compare(tmp_path, {}, {PROPOSAL: DRAFT, META: EXT, TASKS: "- [ ] task\n"})
    assert result["review"] and not result["blocks"]


@pytest.mark.parametrize("text", [
    "~~~text\nStatus: draft\n~~~\n",
    "notes\n" * 16 + "\x60\x60\x60\nStatus: draft\n\x60\x60\x60\n",
    "notes\n" * 15 + "Status: draft\n",
    "notes\u2028Status: draft\n",
    "Status: draft\nStatus: ratified\n",
    "Status: draft\nApproved by: Reviewer\n",
])
def test_only_real_draft_headers_permit_alias_projection(tmp_path, text):
    result = compare(tmp_path, {PROPOSAL: text, META: ORIGIN}, {META: EXT})
    assert any(p == META and "unclassified" in msg for p, msg in result["blocks"])


def test_real_line_limit_and_fenced_examples(tmp_path):
    text = "notes\u2028matter\r\n" * 14 + "Status: draft\r\n~~~\nStatus: ratified\n~~~\n"
    result = compare(tmp_path, {PROPOSAL: text, META: ORIGIN}, {META: EXT})
    assert result["review"] and not result["blocks"]


@pytest.mark.parametrize("operation", ["ADDED", "MODIFIED"])
def test_removal_changes_requirement_and_scenario_even_when_words_match(tmp_path, operation):
    old = f"## {operation} Requirements\n" + BODY
    new = old.replace(operation, "REMOVED")
    result = compare(tmp_path, {DELTA: old}, {DELTA: new})
    rows = [row for row in result["trace"] if row["path"] == DELTA]
    assert {r["kind"] for r in rows} == {"requirement", "scenario"}
    for row in rows:
        assert row["status"] == "edited"
        assert row["before"]["operation"] == operation
        assert row["after"]["operation"] == "REMOVED"
    assert any(p == DELTA and "REMOVED" in msg for p, msg in result["blocks"])


def test_legacy_removal_has_no_new_loss(tmp_path):
    text = "## REMOVED Requirements\n" + BODY
    result = compare(tmp_path, {DELTA: text}, {})
    assert not result["blocks"] and not result["review"]


@pytest.mark.parametrize("suffix", ["", "   ", "label"])
def test_checkbox_counts_with_or_without_a_label_separator(tmp_path, suffix):
    old = "- [x] existing\n- [ ]" + suffix + "\n"
    result = compare(tmp_path, {TASKS: old}, {TASKS: old.replace("[ ]", "[x]")})
    assert any(p == TASKS and "task identity or state" in msg for p, msg in result["blocks"])


def test_marker_inside_example_cannot_change_wrapper_verdict(tmp_path):
    old = "- [x] existing\n~~~\n- [ ]\n~~~\n"
    result = compare(tmp_path, {TASKS: old}, {TASKS: old.replace("[ ]", "[x]")})
    assert any(p == TASKS and "task identity or state" in msg for p, msg in result["blocks"])


def test_existing_packet_without_proposal_cannot_be_reclassified_as_new(tmp_path):
    result = compare(tmp_path, {TASKS: "- [ ] existing\n"}, {PROPOSAL: DRAFT, META: EXT})
    assert any(p == META and "no metadata" in msg for p, msg in result["blocks"])


def test_changed_operation_is_scoped_to_its_section(tmp_path):
    old = ("## ADDED Requirements\n" + BODY + "\n## MODIFIED Requirements\n" +
           BODY.replace("Access", "Review"))
    new = old.replace("ADDED", "REMOVED")
    result = compare(tmp_path, {DELTA: old}, {DELTA: new})
    rows = [row for row in result["trace"] if row["path"] == DELTA]
    assert [row["status"] for row in rows] == ["edited", "edited", "unchanged", "unchanged"]


@pytest.mark.parametrize("record, field", [
    ("The [owner decision](review/ratification.md) assigns the upstream shared\n"
     "contracts to [feature 051](specs/051/spec.md).\n", "review/ratification.md"),
    ("The [owner decision](review/decision.md) assigns the upstream shared\n"
     "contracts to [feature 051](specs/051/spec.md).\n", "specs/051/spec.md"),
    ("See [the evidence](review/ratification-2026-11-09.md).\n", "2026-11-09"),
    ("**RATIFIED 2026-09-01 BY DIRECT RULING** — owner, in session\n"
     "record at review/ratification.md\n", "**RATIFIED 2026-09-01 BY DIRECT RULING**"),
    ("**RATIFIED AS DISCLOSED.** Owner agreed to\nonly two codes.\n", "two codes"),
    ("**APPROVED by owner** at 12:00Z\n", "12:00Z"),
])
def test_inline_citations_and_direct_rulings_protect_their_continuation(tmp_path, record, field):
    old = "# Checklist\n\n" + record + "\n- [x] checked\n"
    new = old.replace(field, "NOT RATIFIED")
    report = compare(tmp_path, {TASKS: old}, {TASKS: new})
    assert report["blocks"] == [[TASKS, "Ratification or approval evidence changed"]]


INDEX = ("# Overview\n\n## OpenSpec Records\n\n"
         "- [Independent components](openspec/changes/split/proposal.md)\n"
         "  · [Ratified 2026-12-27](openspec/changes/split/review/ratification.md)\n"
         "  · [Public checks](review/qualification.md)\n"
         "  · Adoption pending\n\n## Install\n\nInstructions here.\n")


@pytest.mark.parametrize("field", [
    "2026-12-27", "split/proposal.md", "review/ratification.md",
    "review/qualification.md", "Adoption pending",
])
def test_readme_index_changed_authority_blocks_and_includes_both_sides(tmp_path, field):
    revised = INDEX.replace(field, "changed")
    result = compare(tmp_path, {"README.md": INDEX}, {"README.md": revised})
    assert result["blocks"] == [["README.md", "Ratification or approval evidence changed"]]
    assert any(line.startswith("-") and field in line for line in result["diff"])
    assert any(line.startswith("+") and "changed" in line for line in result["diff"])


@pytest.mark.parametrize("revised", [
    INDEX.replace("Instructions here.", "Revised instructions."),
    INDEX.replace("Instructions here.", "Installation requires approval."),
    INDEX.replace("- [Independent", "- [New](new/proposal.md) — draft.\n\n- [Independent"),
])
def test_readme_prose_and_new_drafts_are_reviewable(tmp_path, revised):
    result = compare(tmp_path, {"README.md": INDEX}, {"README.md": revised})
    assert result["review"] and result["diff"] and not result["blocks"]


@pytest.mark.parametrize("citation", [
    "Ratified: 2026-11-09 by Reviewer", "Ratified by: change-access", "Status: ratified",
])
def test_losing_an_effective_header_at_line_sixteen_blocks(tmp_path, citation):
    old = "notes\u2028details\r\n" * 14 + citation + "\r\n\r\n- [x] checked\r\n"
    new = "\r\n" + old
    report = compare(tmp_path, {TASKS: old}, {TASKS: new})
    assert report["blocks"] == [[TASKS, "Ratification or approval evidence changed"]]


@pytest.mark.parametrize("hidden", ["Status: ratified", "Status: standard", "Ratified by: change"])
def test_fenced_lifecycle_authority_cannot_be_overridden_by_visible_draft(tmp_path, hidden):
    proposal = "~~~text\n" + hidden + "\n~~~\nStatus: draft\n"
    result = compare(tmp_path, {PROPOSAL: proposal, META: ORIGIN}, {META: EXT})
    assert any(p == META and "unclassified" in msg for p, msg in result["blocks"])


@pytest.mark.parametrize("path", [
    "openspec/specs/.hidden/spec.md", "openspec/specs/area/.hidden/child/spec.md",
    PACKET + "specs/.hidden/spec.md", PACKET + "specs/area/.hidden/spec.md",
    "openspec/changes/.hidden/specs/access/spec.md",
    "openspec/specs/spec.md", PACKET + "specs/spec.md",
])
def test_excluded_trace_blocks_despite_visible_sibling(tmp_path, path):
    report = compare(tmp_path, {DELTA: BODY, path: BODY}, {})
    assert [r["status"] for r in report["trace"] if r["path"] == path] == ["unchanged"] * 2
    assert any(p == path and "coverage" in msg for p, msg in report["blocks"])


@pytest.mark.parametrize("record, field", [
    ("- [x] 1.1 **RATIFICATION by Owner**\n"
     "      verbatim D10 A, D13 A, ratify #645, at head\n"
     "      22afb198049652ab30afd74eee62ce3c308da930\n"
     "      review/ratification-2026-09-04.md\n", "22afb198"),
    ("- [x] 1.1 Owner answers the open questions.\n"
     "      **RULED: Owner, verbatim accept all A**\n"
     "      review/ratification-2026-09-13.md\n", "RULED: Owner"),
    ("- [x] 7.1 Decisions completed\n"
     "      OD-2 VETOED, OD-4 APPROVED as authored\n", "APPROVED"),
    ("- [x] 5.1 Ratify or refuse.\n\n"
     "  Owner ratified it in session at 2026-09-07T12:32:44Z\n", "ratified it"),
    ("- [x] 2.1 Record the decision\n"
     "  - Owner: Reviewer\n  - Evidence: review/ratification.md\n", "Reviewer"),
    ("The owner chose option A\n"
     "in the [owner decision](review/decision.md).\n", "option A"),
])
def test_wrapped_task_rulings_keep_the_whole_entry(tmp_path, record, field):
    old = record + "\n- [ ] separate task\n"
    new = old.replace(field, "reversed")
    assert inventory.tasks(old) == inventory.tasks(new)
    report = compare(tmp_path, {TASKS: old}, {TASKS: new})
    assert report["blocks"] == [[TASKS, "Ratification or approval evidence changed"]]


def test_unrelated_paragraph_after_a_ruled_task_is_reviewable(tmp_path):
    old = "- [x] 1.1 Recorded\n  OD-4 APPROVED\n\nSeparate note\n"
    report = compare(tmp_path, {TASKS: old}, {TASKS: old.replace("note", "example")})
    assert report["review"] and not report["blocks"]


@pytest.mark.parametrize("section", ["Documentation", "OpenSpec Records", "Overview"])
def test_index_decisions_bind_the_proposal_in_every_section(tmp_path, section):
    old = (f"## {section}\n\n- [Omnigate Rings](rings/proposal.md)\n"
           "  · [Design](rings/design.md)\n"
           "  · [Ratification at 911804c8a](rings/review/ratification.md)\n"
           "  · [Approved inputs](rings/review/packet.sha256)\n")
    revised = old.replace("rings/proposal.md", "other/proposal.md")
    report = compare(tmp_path, {"README.md": old}, {"README.md": revised})
    assert report["blocks"] == [["README.md", "Ratification or approval evidence changed"]]


def test_new_draft_beside_a_documentation_ruling_is_reviewable(tmp_path):
    old = INDEX.replace("OpenSpec Records", "Documentation")
    revised = old.replace("- [Independent", "- [New](new/proposal.md) — draft.\n- [Independent")
    result = compare(tmp_path, {"README.md": old}, {"README.md": revised})
    assert result["review"] and not result["blocks"]


DEFERRED = "- [~] F2 Each domain's own pack\n  Owner: each domain.\n"


@pytest.mark.parametrize("replacement", [
    "", DEFERRED.replace("[~]", "[x]"), DEFERRED.replace("[~]", "[ ]"),
    DEFERRED.replace("each domain.", "someone else."),
])
def test_deferred_task_and_owner_are_preserved_in_a_mixed_list(tmp_path, replacement):
    old = "- [x] done\n- [ ] later\n" + DEFERRED + "- [~] F3 separate\n"
    report = compare(tmp_path, {TASKS: old}, {TASKS: old.replace(DEFERRED, replacement)})
    assert report["blocks"] == [[TASKS, "Unverifiable tasks or changed task identity or state"]]


def test_deferred_only_list_allows_unrelated_prose_changes(tmp_path):
    old = DEFERRED + "\nSeparate note.\n"
    result = compare(tmp_path, {TASKS: old}, {TASKS: old.replace("note", "example")})
    assert result["review"] and not result["blocks"]


@pytest.mark.parametrize("prior_tasks", ["- [ ] existing\n", "Approved by: Reviewer\n- [x] done\n"])
def test_existing_metadata_cannot_gain_draft_status_from_the_projection(tmp_path, prior_tasks):
    result = compare(tmp_path, {META: ORIGIN, TASKS: prior_tasks}, {PROPOSAL: DRAFT, META: EXT})
    assert [META, "Approval-bound or unclassified metadata changed"] in result["blocks"]
    assert [PROPOSAL, "Existing decision or unverified new approval"] in result["blocks"]


@pytest.mark.parametrize("field", ["model-one", "owner-note", "2026-09-07"])
def test_dated_amendment_keeps_quoted_instruction_and_evidence(tmp_path, field):
    body = ("- [x] Author the roster\n"
            "      **AMENDED 2026-09-07** (in-session instruction)\n"
            "      verbatim *\"R1 lead-architect model-one\"*\n"
            "      [decision](owner-note)\n")
    result = compare(tmp_path, {TASKS: body}, {TASKS: body.replace(field, "other")})
    assert [TASKS, "Ratification or approval evidence changed"] in result["blocks"]


@pytest.mark.parametrize("update", ["", "**Owner: a different domain.**", "**Owner: original.**"])
def test_deferred_group_keeps_its_owner_and_exit_condition(tmp_path, update):
    group = "**Owner: original.**\n**Exit condition: accepted.**"
    old = group + "\n\n- [~] First\n- [~] Second\n"
    assert compare(tmp_path, {TASKS: old}, {TASKS: old.replace(group, update)})["blocks"]


@pytest.mark.parametrize("entry", [
    "- [Record](openspec/changes/sample/proposal.md) — authorized naming-maintenance",
    "The [authorized recovery proposal](openspec/changes/sample/proposal.md),\n"
    "[plan](plan.md) and [evidence](record.md) record the decision.",
])
def test_readme_authorization_in_list_or_prose_blocks_on_edit(tmp_path, entry):
    revised = entry.replace("authorized", "withdrawn")
    assert compare(tmp_path, {"README.md": entry}, {"README.md": revised})["blocks"]


@pytest.mark.parametrize("path,body,old,new", [
    (TASKS, "- [x] Check the gate\n  - Gate evidence ACCEPTED by the operator on 2026-08-26\n"
            "    See proof.md.\n", "ACCEPTED", "REVOKED"),
    (TASKS, "- [x] Check the gate\n  - Gate evidence ACCEPTED by the operator on 2026-08-26\n"
            "    See proof.md.\n", "proof.md", "other.md"),
    ("README.md", "- [Naming record](docs/naming.md) **amended 2026-09-08**\n",
     "2026-09-08", "2026-09-09"),
])
def test_operator_acceptance_and_index_amendments_are_frozen(tmp_path, path, body, old, new):
    result = compare(tmp_path, {path: body}, {path: body.replace(old, new)})
    assert [path, "Ratification or approval evidence changed"] in result["blocks"]


@pytest.mark.parametrize("label", ["Owner", "Exit condition"])
def test_shared_responsibility_cannot_move_across_a_deferred_task(tmp_path, label):
    a, b = f"**{label}: A.**", f"**{label}: B.**"
    original = "\n\n".join([a, "- [~] First", "- [~] Second", b, "- [~] Third"])
    revised = "\n\n".join([a, "- [~] First", b, "- [~] Second", "- [~] Third"])
    assert not inventory.tasks_preserved(original, revised)
    assert compare(tmp_path, {TASKS: original}, {TASKS: revised})["blocks"]


# Immutable #1334 handoff. The candidate transition must be review-only.
LEASE_FILE = "openspec/changes/fix-hosted-qualification-lease-budget/tasks.md"
LEASE_PROPOSAL = LEASE_FILE.removesuffix("tasks.md") + "proposal.md"
LEASE_OLD = '''# Governance handoff to the existing adapter feature

Status: draft; no implementation authority

This factory packet has no duplicate implementation checklist. The sole executable
list is openXwallet specs/017-protected-runtime-qualification/tasks.md T012T02-T012T06.

1. Owner source acceptance must name this exact proposal head before its allocation
   is applied. The earlier #1332/#76 source acceptance covers the original cap only.
2. T012T02 realizes trusted pre-use qualification entry and the same original Decision;
   T012T03 retains actual proof/replay and approved claim/worker controls.
3. T012T04 keeps pure reporting and independent same-scope cleanup without retries.
4. T012T05 measures the actual hosted positive/boundaries, preserves every baseline
   node/fingerprint/anchor and commits no guessed future counts.
5. T012T06 records the as-built result and original limits, runs ordered/full/native
   gates and externally verifies exact fixture teardown. Operational T013-T015 and
   all later source/human/domain/consumer gates remain separate.

Artifact completion or apply-ready status does not ratify the allocation, commission
operational services or grant setup/dispatch. Feedback remains deferred and neither
historical blocked write is replayed.
'''
LEASE_CHECK = "- [ ] 1.1 Verify owner source acceptance for this exact revision before applying its allocation."
LEASE_NEW = LEASE_OLD.replace("\n1. Owner source", "\n" + LEASE_CHECK + "\n\n1. Owner source")
FACTORY = "https://github.com/opensoft/openXfactory.git"
LEASE_DIR = LEASE_FILE.rsplit("/", 1)[0]
LEASE_TREE = "6dd7598581fda488b17361f86d94bdfd8f5fd845"


def _read_lease_packet(repo, revision):
    # A Git tree binds names, modes and object IDs. Local files and the index
    # must not silently replace the committed packet this diagnostic compares.
    tree = inventory.git(repo, "rev-parse", "--verify", f"{revision}:{LEASE_DIR}").decode().strip()
    assert tree == LEASE_TREE, "Active #1334 packet changed; retire or re-review the transition"
    entries = []
    for row in inventory.git(repo, "ls-tree", "-rz", LEASE_TREE).split(b"\0"):
        if not row:
            continue
        meta, name = row.split(b"\t", 1)
        mode, kind, oid = meta.decode().split()
        assert kind == "blob" and mode == "100644"
        data = inventory.git(repo, "cat-file", "blob", oid)
        entries.append((f"{LEASE_DIR}/{name.decode()}", mode, data))
    assert len(entries) == 6
    return tuple(entries)


def _isolate_git(monkeypatch):
    # A hook can export an absolute Git directory or index. A change of
    # working directory alone would still write to the caller's repository.
    for name in tuple(os.environ):
        if name.startswith("GIT_"):
            monkeypatch.delenv(name)
    monkeypatch.setenv("GIT_CONFIG_NOSYSTEM", "1")
    monkeypatch.setenv("GIT_CONFIG_GLOBAL", os.devnull)
    # Missing objects must fail locally, even with older partial-clone clients.
    monkeypatch.setenv("GIT_NO_LAZY_FETCH", "1")
    monkeypatch.setenv("GIT_TERMINAL_PROMPT", "0")
    monkeypatch.setenv("GIT_ALLOW_PROTOCOL", "")


def _init_git(monkeypatch, repo):
    _isolate_git(monkeypatch)
    repo.mkdir()
    inventory.git(repo, "init", "-q", "--template=")
    git_dir = inventory.git(repo, "rev-parse", "--absolute-git-dir").decode().strip()
    index = inventory.git(repo, "rev-parse", "--git-path", "index").decode().strip()
    assert Path(git_dir).resolve() == repo.resolve() / ".git"
    assert (repo / index).resolve() == repo.resolve() / ".git" / "index"


@pytest.fixture(scope="module")
def lease_packet():
    with pytest.MonkeyPatch.context() as env:
        _isolate_git(env)
        return _read_lease_packet(Path(__file__).resolve().parents[2], "HEAD")


def test_lease_fixtures_leave_inherited_repository_untouched(tmp_path, monkeypatch):
    caller = tmp_path / "caller"
    _init_git(monkeypatch, caller)
    (caller / "staged").write_bytes(b"keep")
    inventory.git(caller, "add", "staged")
    git_dir = caller / ".git"
    protected = (git_dir / "index", git_dir / "config")
    before = [path.read_bytes() for path in protected]
    monkeypatch.setenv("GIT_DIR", str(git_dir))
    monkeypatch.setenv("GIT_WORK_TREE", str(caller))
    monkeypatch.setenv("GIT_INDEX_FILE", str(protected[0]))

    repo = tmp_path / "fixture"
    _init_git(monkeypatch, repo)
    assert os.environ["GIT_NO_LAZY_FETCH"] == "1"
    assert os.environ["GIT_TERMINAL_PROMPT"] == "0"
    assert os.environ["GIT_ALLOW_PROTOCOL"] == ""
    inventory.git(repo, "config", "--add", "remote.origin.url", FACTORY)
    (repo / "sample").write_bytes(b"new")
    inventory.git(repo, "add", "sample")
    assert inventory.git(repo, "ls-files") == b"sample\n"
    assert [path.read_bytes() for path in protected] == before


@pytest.mark.parametrize("drift", ["task", "mode", "sibling"])
def test_lease_baseline_ignores_backups_but_rejects_tree_drift(
        tmp_path, monkeypatch, lease_packet, drift):
    repo = tmp_path / "repo"
    _init_git(monkeypatch, repo)

    def stage(key, mode, data):
        oid = inventory.git(repo, "hash-object", "-w", "--stdin", data=data).decode().strip()
        inventory.git(repo, "update-index", "--add", "--cacheinfo", mode, oid, key)

    for key, mode, data in lease_packet:
        stage(key, mode, data)
    backup = repo / (LEASE_FILE + ".bak")
    backup.parent.mkdir(parents=True)
    backup.write_bytes(b"editor backup")
    original = inventory.git(repo, "write-tree").decode().strip()
    assert _read_lease_packet(repo, original) == lease_packet

    if drift == "task":
        stage(LEASE_FILE, "100644", LEASE_OLD.encode() + b"\n")
    elif drift == "mode":
        proposal = next(data for key, _, data in lease_packet if key == LEASE_PROPOSAL)
        stage(LEASE_PROPOSAL, "100755", proposal)
    else:
        stage(LEASE_FILE + ".bak", "100644", backup.read_bytes())
    changed = inventory.git(repo, "write-tree").decode().strip()
    with pytest.raises(AssertionError, match="Active #1334 packet changed"):
        _read_lease_packet(repo, changed)


@pytest.fixture
def handoff(tmp_path, lease_packet):
    def write(side):
        folder = tmp_path / side
        files = {}
        for key, mode, data in lease_packet:
            if key == LEASE_FILE:
                assert data == LEASE_OLD.encode()
                if side == "after":
                    anchor = b"\n1. Owner source"
                    assert data.count(anchor) == 1
                    data = data.replace(anchor, b"\n" + LEASE_CHECK.encode() + b"\n" + anchor, 1)
                    assert data == LEASE_NEW.encode()
            target = folder / key
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(data)
            files[key] = {"mode": mode, "sha256": inventory.digest(data)}
        return {"files": files}, folder

    a, left = write("before")
    b, right = write("after")
    return a, b, left, right


def blocked(handoff, origin=FACTORY):
    result = inventory.compare(*handoff, origin=origin)
    assert any(p == LEASE_FILE and "task identity" in reason for p, reason in result["blocks"])
    assert not any("unchecked owner verification" in why for _, why in result["review"])


@pytest.mark.parametrize("origin", [
    FACTORY, "git@github.com:opensoft/openXfactory.git", "ssh://git@github.com/opensoft/openXfactory",
])
def test_lease_handoff_needs_explicit_review(handoff, origin):
    result = inventory.compare(*handoff, origin=origin)
    assert not result["blocks"]
    assert any(p == LEASE_FILE and "unchecked owner verification" in why for p, why in result["review"])
    assert inventory.tasks(LEASE_NEW) == [(" ", LEASE_CHECK[6:])]
    assert not inventory.tasks_preserved(LEASE_OLD, LEASE_NEW)


@pytest.mark.parametrize("origin", [
    None, "", "https://github.com/opensoft/adXfactory.git", "git@github.com:fork/openXfactory",
    "https://example.org/opensoft/openXfactory.git", "https://github.com/a/opensoft/openXfactory",
])
def test_no_transition_outside_canonical_repository(handoff, origin):
    blocked(handoff, origin)


@pytest.mark.parametrize("old,new", [
    (LEASE_OLD + " ", LEASE_NEW),
    (LEASE_OLD, LEASE_NEW.replace("[ ]", "[x]")),
    (LEASE_OLD, LEASE_NEW.replace("[ ]", "[~]")),
    (LEASE_OLD, LEASE_NEW.replace("1.1", "1.2")),
    (LEASE_OLD, LEASE_NEW.replace("this exact revision", "a prior revision")),
    (LEASE_OLD, LEASE_NEW.replace("approved claim", "claim")),
    (LEASE_OLD, LEASE_NEW.replace("without retries", "with retries")),
    (LEASE_OLD, LEASE_NEW.replace("T012T06", "T012T07")),
    (LEASE_OLD, LEASE_NEW + LEASE_CHECK + "\n"),
    (LEASE_OLD, LEASE_CHECK + "\n\n" + LEASE_OLD),
    (LEASE_OLD, LEASE_NEW.replace("\n", "\r\n")),
    (LEASE_OLD, LEASE_NEW + " "),
    (LEASE_NEW, LEASE_OLD),
    ("No work.\n", "No work.\n" + LEASE_CHECK + "\n"),
])
def test_other_handoffs_still_block(handoff, old, new):
    for side, text in enumerate([old, new]):
        (handoff[side + 2] / LEASE_FILE).write_bytes(text.encode())
        handoff[side]["files"][LEASE_FILE]["sha256"] = inventory.digest(text.encode())
    blocked(handoff)


@pytest.mark.parametrize("side", [0, 1])
@pytest.mark.parametrize("key", [LEASE_FILE, LEASE_PROPOSAL])
@pytest.mark.parametrize("mutation", ["missing", "mismatch", "mode"])
def test_lease_inventory_must_match_materialization(handoff, side, key, mutation):
    entry = handoff[side]["files"][key]
    if mutation == "missing":
        del entry["sha256"]
    elif mutation == "mode":
        entry["mode"] = "100755"
    else:
        entry["sha256"] = inventory.digest(LEASE_NEW.replace("[ ]", "[x]").encode())
    blocked(handoff)


@pytest.mark.parametrize("side", [0, 1, None])
@pytest.mark.parametrize("mutation", ["bytes", "omitted", "substitute", "extra", "untracked"])
def test_lease_requires_all_and_only_original_siblings(handoff, side, mutation):
    path = LEASE_PROPOSAL.removesuffix("proposal.md") + "evidence.md"
    for i in ([0, 1] if side is None else [side]):
        files, root = handoff[i]["files"], handoff[i + 2]
        if mutation == "omitted":
            del files[path]
            (root / path).unlink()
        elif mutation in ("extra", "untracked"):
            other = path + ".new"
            (root / other).write_bytes(b"added")
            if mutation == "extra":
                files[other] = {"mode": "100644", "sha256": inventory.digest(b"added")}
        else:
            (root / path).write_bytes(b"substituted")
            if mutation == "substitute":
                files[path]["sha256"] = inventory.digest(b"substituted")
    blocked(handoff)


def test_handoff_is_bound_to_the_path(handoff):
    for i in (0, 1):
        files, root = handoff[i]["files"], handoff[i + 2]
        other = LEASE_FILE.replace("tasks.md", "nested/tasks.md")
        (root / other).parent.mkdir()
        (root / LEASE_FILE).rename(root / other)
        files[other] = files.pop(LEASE_FILE)
    assert inventory.compare(*handoff, origin=FACTORY)["blocks"]


@pytest.mark.parametrize("proposal", ["", DRAFT, "---\nStatus: ratified\n---\n"])
def test_unrelated_or_unverified_draft_is_ineligible(handoff, proposal):
    for i in (0, 1):
        (handoff[i + 2] / LEASE_PROPOSAL).write_bytes(proposal.encode())
        handoff[i]["files"][LEASE_PROPOSAL]["sha256"] = inventory.digest(proposal.encode())
    blocked(handoff)


FORK = "https://github.com/example/openXfactory.git"


def _commit_packet(repo, handoff, origin):
    inventory.git(repo, "remote", "add", "origin", origin)
    for side in handoff[2:]:
        shutil.copytree(side, repo, dirs_exist_ok=True)
        inventory.git(repo, "add", "openspec")
        inventory.git(repo, "-c", "user.name=Fixture", "-c", "user.email=test@example.invalid",
                      "commit", "-qm", side.name)
    return inventory.git(repo, "rev-parse", "HEAD").decode().strip()


def _report_without_install(monkeypatch, tmp_path, repo, before, after):
    def rehearse(_out, _temp, _left, _right, _candidate, _slug, report):
        report.update(validation={}, archives=[])

    monkeypatch.setattr(command, "rehearse", rehearse)
    manifest = tmp_path / "candidate.yaml"
    manifest.write_text("fixture")
    monkeypatch.setenv(command.SELECTOR, str(manifest))
    out = tmp_path / "report"
    assert command.main(["compare", "--repo", str(repo), "--before", before,
                         "--after", after, "--candidate-pin", str(manifest),
                         "--output", str(out)]) == 1
    return json.loads((out / "report.json").read_bytes())


@pytest.mark.parametrize("linked,origin", [(False, FORK), (True, FORK), (True, FACTORY)])
def test_lease_command_reads_requested_checkout_despite_inherited_git(
        handoff, tmp_path, monkeypatch, linked, origin):
    chosen, other = tmp_path / "chosen", tmp_path / "other"
    _init_git(monkeypatch, chosen)
    _init_git(monkeypatch, other)
    canonical = origin == FACTORY
    expected = _commit_packet(chosen, handoff, origin)
    parent = inventory.git(chosen, "rev-parse", "HEAD^").decode().strip()
    (other / "unrelated").touch()
    inventory.git(other, "add", "unrelated")
    assert _commit_packet(other, handoff, FORK if canonical else FACTORY) != expected
    if linked:
        target = tmp_path / "linked"
        inventory.git(chosen, "worktree", "add", "-q", "--detach", str(target), "HEAD")
    else:
        target = chosen
    foreign = other / ".git"
    monkeypatch.setenv("GIT_DIR", str(foreign))
    monkeypatch.setenv("GIT_WORK_TREE", str(other if canonical else target))
    monkeypatch.setenv("GIT_COMMON_DIR", str(foreign))
    monkeypatch.setenv("GIT_OBJECT_DIRECTORY", str(foreign / "objects"))
    monkeypatch.setenv("GIT_INDEX_FILE", str(foreign / "index"))
    report = _report_without_install(monkeypatch, tmp_path, target, "HEAD^", "HEAD")
    assert report["repository"] == ("opensoft/openXfactory" if canonical else "example/openXfactory")
    assert (report["before"], report["after"]) == (parent, expected)
    assert report["verdict"] == ("REVIEW" if canonical else "BLOCKED")
    assert not report["release_authorized"]
    assert any("unchecked owner verification" in why for _, why in report["review"]) == canonical
    assert os.environ["GIT_DIR"] == str(foreign)


def test_lease_command_rejects_another_linked_checkout(tmp_path, monkeypatch):
    repo = tmp_path / "repo"
    _init_git(monkeypatch, repo)
    inventory.git(repo, "-c", "user.name=Fixture", "-c", "user.email=test@example.invalid",
                  "commit", "--allow-empty", "-qm", "fixture")
    linked = tmp_path / "linked"
    inventory.git(repo, "worktree", "add", "-q", "--detach", str(linked), "HEAD")
    alias = tmp_path / "alias"
    alias.mkdir()
    shutil.copyfile(linked / ".git", alias / ".git")
    with pytest.raises(ValueError, match="checkout"):
        command._check_checkout(alias)


@pytest.mark.parametrize("scope", ["worktree", "include", "global"])
def test_lease_origin_requires_a_checkout_binding(tmp_path, monkeypatch, scope):
    repo = tmp_path / "repo"
    _init_git(monkeypatch, repo)
    if scope == "worktree":
        inventory.git(repo, "config", "extensions.worktreeConfig", "true")
        inventory.git(repo, "config", "--worktree", "remote.origin.url", FACTORY)
    else:
        config = tmp_path / "origin.config"
        inventory.git(repo, "config", "--file", str(config), "remote.origin.url", FACTORY)
        if scope == "global":
            monkeypatch.setenv("GIT_CONFIG_GLOBAL", str(config))
            with pytest.raises(ValueError, match="No repository or worktree origin"):
                command._checkout_origin(repo)
            return
        inventory.git(repo, "config", "include.path", str(config))
    assert command._checkout_origin(repo) == FACTORY
    assert command._review_origin(repo, FACTORY) == FACTORY


def test_lease_command_keeps_external_url_rewrites_visible(tmp_path, monkeypatch):
    repo = tmp_path / "repo"
    _init_git(monkeypatch, repo)
    inventory.git(repo, "remote", "add", "origin", FACTORY)
    config = tmp_path / "external.config"
    inventory.git(repo, "config", "--file", str(config), f"url.{FORK}.insteadOf", FACTORY)
    monkeypatch.setenv("GIT_CONFIG_GLOBAL", str(config))
    assert command._review_origin(repo, FACTORY) is None


@pytest.mark.parametrize("urls,rewrite,verdict", [
    ([FACTORY], False, "REVIEW"),
    ([FORK, FACTORY], False, "BLOCKED"),
    ([FACTORY, FORK], False, "BLOCKED"),
    ([FACTORY, FACTORY], False, "BLOCKED"),
    ([FACTORY], True, "BLOCKED"),
])
def test_lease_command_requires_one_matching_fetch_url(
        handoff, tmp_path, monkeypatch, urls, rewrite, verdict):
    # Real Git origin selection, local snapshots, no installer or network.
    repo = tmp_path / "repo"
    _init_git(monkeypatch, repo)
    for url in urls:
        inventory.git(repo, "config", "--add", "remote.origin.url", url)
    if rewrite:
        inventory.git(repo, "config", f"url.{FORK}.insteadOf", FACTORY)
    if urls == [FORK, FACTORY] or rewrite:
        assert inventory.git(repo, "remote", "get-url", "origin").decode().strip() == FORK

    def snapshot(_repo, ref, dest):
        i = ["before", "after"].index(ref)
        shutil.copytree(handoff[i + 2], dest)
        return {**handoff[i], "commit": ref}

    monkeypatch.setattr(command, "snapshot", snapshot)
    report = _report_without_install(monkeypatch, tmp_path, repo, "before", "after")
    assert report["verdict"] == verdict and not report["release_authorized"]
    assert any(p == LEASE_FILE for p, _ in report["blocks"]) == (verdict == "BLOCKED")
    assert any("unchecked owner verification" in why for _, why in report["review"]) == (
        verdict == "REVIEW")
