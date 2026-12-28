"""Approval evidence and operation semantics must survive a CLI migration."""

import pytest

from scripts.migration_assurance import inventory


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
