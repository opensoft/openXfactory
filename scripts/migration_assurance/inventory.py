"""Read exact Git objects and conservatively classify migration differences."""

from __future__ import annotations

import difflib
import hashlib
import os
import re
import subprocess
from collections import Counter
from pathlib import Path, PurePosixPath

from ..doc_health.corpus import STATUS_SCAN_LINES, parse_status
from ..doc_health.lines import join_rows, split_keepends
from ..doc_health.packet_metadata import PacketMetadataError, read_packet


def unique(pairs):
    """Reject duplicate JSON fields in validation receipts and operator evidence."""
    value = {}
    for k, v in pairs:
        if k in value:
            raise ValueError(f"Duplicate key {k}")
        value[k] = v
    return value


def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


# Git hooks export repository-local state that can override even an explicit -C.
# Preserve the caller's URL rewrite rules so a redirected fetch still refuses.
_REPOSITORY_ENV = frozenset({
    "GIT_DIR", "GIT_WORK_TREE", "GIT_IMPLICIT_WORK_TREE", "GIT_COMMON_DIR",
    "GIT_INDEX_FILE", "GIT_OBJECT_DIRECTORY", "GIT_ALTERNATE_OBJECT_DIRECTORIES",
    "GIT_CONFIG", "GIT_PREFIX", "GIT_GRAFT_FILE", "GIT_SHALLOW_FILE",
    "GIT_REPLACE_REF_BASE", "GIT_QUARANTINE_PATH",
})


def git_environment():
    """Use local objects only and never modify the caller's environment."""
    env = {k: v for k, v in os.environ.items() if k not in _REPOSITORY_ENV}
    env.update(GIT_ALLOW_PROTOCOL="", GIT_NO_LAZY_FETCH="1", GIT_TERMINAL_PROMPT="0")
    return env


def git(repo: Path, *args: str, data=None) -> bytes:
    return subprocess.run(
        ["git", "--no-replace-objects", "-C", str(repo), *args], input=data,
        stdout=subprocess.PIPE, check=True, timeout=180, env=git_environment(),
    ).stdout


def snapshot(repo: Path, ref: str, dest: Path) -> dict:
    """Keep the README index for comparison, materialize only OpenSpec for the CLIs."""
    oid = git(repo, "rev-parse", "--verify", "--end-of-options",
              ref + "^{commit}").decode().strip()
    inventory = {}
    blobs = []
    for item in git(repo, "ls-tree", "-rz", oid).split(b"\0"):
        if not item:
            continue
        fields, raw = item.split(b"\t", 1)
        mode, kind, blob = fields.decode().split()
        path = raw.decode("utf-8")
        inventory[path] = {"mode": mode, "oid": blob}
        if path == "openspec" or path.startswith("openspec/"):
            parts = path.split("/")
            if (kind != "blob" or mode not in ("100644", "100755")
                    or "\\" in path or any(p in ("", ".", "..", ".git") for p in parts)):
                raise ValueError(f"Unsupported corpus entry {path}")
            blobs.append((path, blob))
    if not blobs:
        raise ValueError(f"Empty OpenSpec corpus at {oid}")
    result = {"commit": oid, "files": inventory}
    if "README.md" in inventory:
        index = inventory["README.md"]
        if index["mode"] not in ("100644", "100755"):
            raise ValueError("Unsupported README.md entry")
        blobs.append(("README.md", index["oid"]))
    dest.mkdir()
    payload = git(repo, "cat-file", "--batch", data=b"".join(
        key.encode() + b"\n" for _, key in blobs))
    offset = 0
    for path, key in blobs:
        stop = payload.index(b"\n", offset)
        obj, kind, size = payload[offset:stop].decode().split()
        offset = stop + 1
        data = payload[offset:offset + int(size)]
        offset += len(data) + 1
        if obj != key or kind != "blob" or len(data) != int(size):
            raise ValueError(f"Incomplete Git object for {path}")
        inventory[path]["sha256"] = digest(data)
        if path == "README.md":
            result["readme"] = data.decode()
            continue
        target = dest / path
        target.parent.mkdir(exist_ok=True, parents=True)
        target.write_bytes(data)
        target.chmod(int(inventory[path]["mode"], 8) & 0o777)
    return result


SPEC = re.compile(r"openspec/(?:changes/[^/]+/)?specs/(?:(?P<capability>.+)/)?spec\.md$")
PACKET = re.compile(r"openspec/changes/([^/]+)/(.+)$")
HEADER = re.compile(r"^(### Requirement|#### Scenario):\s*(.+?)\s*$")
OPERATION = re.compile(r"^##\s+(ADDED|MODIFIED|REMOVED|RENAMED)\s+Requirements\s*$", re.I)
AUTHORITY = re.compile(
    r"^(?:(?:ratified|approved|reviewed|ratification|approval|reviewers?)"
    r"(?:[ _-](?:by|on|date|record|evidence|link))?[ \t]*:|"
    r"Status:[ \t]*(?:ratified|approved|standard|superseded|retired)\b)", re.I,
)
# Decisions can appear in prose, Markdown links, emphasis or a dated ruling,
# independently of the lifecycle citation at the beginning of the document.
DECISION = re.compile(
    r"\[[^\[\]]*\b(?:ratified|ratification|approval|approved|owner decision|direct ruling)\b"
    r"[^\[\]]*\]|\breview/(?:ratification|approval|decision|ruling)[-_./]|"
    r"(?:\*\*|__)(?:ratified|approved)\b|\bby direct ruling\b|"
    r"\b(?:ratified|approved)\s+(?:by\b|on\b|\d{4}-)", re.I,
)
RULING = re.compile(
    r"\b(?:approved|ratified|ratification|ruled|ruling|owner decision|vetoed|rejected|"
    r"amended|authori[sz](?:ed|ation)|in[- ]session|verbatim|accepted|revoked|withdrawn)\b", re.I,
)
RESPONSIBILITY = re.compile(
    r"\b(?:owner|exit condition)\s*:", re.I,
)
LIST_ITEM = re.compile(r"^([ \t]*)(?:[-+*]|\d+[.)])[ \t]+")
INDEX_DECISION = re.compile(
    r"\b(?:approval|merged|landed|archived)\b",
    re.I,
)
FENCE = re.compile(r"^ {0,3}(\x60{3,}|~{3,})")
TASK = re.compile(r"^\s*[-*+]\s+\[([ xX~])\](.*)$")
SIGNALS = re.compile(
    r"\b(?:SHALL(?: NOT)?|MUST(?: NOT)?|SHOULD(?: NOT)?|MAY(?: NOT)?|"
    r"never|only|unless|without|all|each|every|any|human|independent|"
    r"approval|approved|reject|deny|allow|production|executor|operator|"
    r"\d+(?:\.\d+)?(?:%|ms|s|h|d)?)\b|`[^`\n]+`", re.I,
)


def visible_lines(text):
    """Ignore headings and checkboxes inside fenced examples, including nested fences."""
    fence = ""
    for number, (line, _) in enumerate(split_keepends(text), 1):
        if fence:
            if re.fullmatch(r" {0,3}" + fence[0] + "{%d,}" % len(fence) + r"\s*", line):
                fence = ""
        elif match := FENCE.match(line):
            fence = match[1]
        else:
            yield number, line


def sections(text: str) -> dict:
    """Scope a scenario to its parent requirement. Refuse ambiguous matches."""
    rows = {}
    requirement = ""
    current = None
    operation = None
    lines = split_keepends(text)
    for number, line in visible_lines(text):
        if not re.match(r"^#{1,4}\s", line):
            continue
        if current:
            rows[current]["end"] = number - 1
            current = None
        if re.match(r"^#{1,3}\s", line):
            requirement = ""
        if re.match(r"^#{1,2}\s", line):
            heading = OPERATION.fullmatch(line)
            operation = heading[1].upper() if heading else None
        match = HEADER.fullmatch(line)
        if not match:
            continue
        if match[1] == "### Requirement":
            requirement = match[2]
            current = (requirement, "")
        else:
            if not requirement:
                raise ValueError(f"Orphan scenario on line {number}")
            current = (requirement, match[2])
        if current in rows:
            raise ValueError(f"Duplicate heading on line {number}: {current}")
        rows[current] = {"line": number, "end": len(lines), "operation": operation}
    for row in rows.values():
        body = join_rows(lines[row["line"] - 1:row["end"]])
        row["sha256"] = digest(body.encode())
        row["signals"] = dict(Counter(m[0].casefold() for m in SIGNALS.finditer(body)))
    return rows


def tasks(text):
    # A bare "- [ ]" still holds the governed archive wrapper.
    # Deferred obligations also record the responsible owner on later lines.
    rows = []
    for entry in _entries(text):
        deferred = "\n".join(entry)
        for line in entry:
            if match := TASK.match(line):
                label = deferred if match[1] == "~" else match[2].strip()
                rows.append((match[1].lower(), label))
    return rows


# #1334 packet tree 6dd7598581fda488b17361f86d94bdfd8f5fd845. Remove this
# one-time comparison when the handoff is superseded. It grants no approval.
_LEASE_DIR = "openspec/changes/fix-hosted-qualification-lease-budget/"
_LEASE_INPUT = {
    ".openspec.yaml":
        "db997d460a2d6d123d14faf903215b90f63faf4e7e2dadacfdab82c07857e113",
    "design.md":
        "4508d622fa23cc109186e5c5d98cd0af8f7d0a63fd27c830f8f9ae6a1719e3f4",
    "evidence.md":
        "63f7725371d2bd418715e17789cce0e0a5d0ce2af56b58cfc4bf9b7bbca984b0",
    "proposal.md":
        "436a11ab141e3d24ee35b53a2b7f3b703820f6f7bfad10eae72e590ba716cafd",
    "specs/hosted-qualification-lease-budget/spec.md":
        "0968f99f02260c00d6af77f45c4b9d356746047a1f57feed812c38529cf59627",
    "tasks.md":
        "dc33a9fc9a523f36cd6577c1a55ee07508c94352a06f224d200714926f6433ee",
}
_LEASE_OUTPUT = "184f6cb17e9410f9d79bbbd3feec5adc8c6d19400d38c890d44a0b6fa90e4bbb"
_FACTORY_REMOTE = re.compile(
    r"(?:https://github\.com/|git@github\.com:|ssh://git@github\.com/)"
    r"opensoft/openXfactory(?:\.git)?", re.ASCII | re.I,
)


def _lease_packet(files, root, expected):
    """Bind both the inventory and the materialized packet to the reviewed bytes."""
    folder = root / _LEASE_DIR
    paths = {_LEASE_DIR + name for name in expected}
    if paths != {p for p in files if p.startswith(_LEASE_DIR)}:
        return False
    if folder.is_symlink() or not folder.is_dir():
        return False
    actual = set()
    for entry in folder.rglob("*"):
        if entry.is_symlink():
            return False
        if not entry.is_dir():
            actual.add(entry.relative_to(root).as_posix())
    if actual != paths:
        return False
    for name, checksum in expected.items():
        path = _LEASE_DIR + name
        item = files[path]
        if item.get("mode") != "100644" or item.get("sha256") != checksum:
            return False
        if not (root / path).is_file() or digest((root / path).read_bytes()) != checksum:
            return False
    return True


def _lease_handoff_transition(path, old, new, before, after, left, right, origin):
    """Only this factory's original handoff may gain one unchecked review task."""
    if path != _LEASE_DIR + "tasks.md" or not _FACTORY_REMOTE.fullmatch(origin or ""):
        return False
    if digest(old.encode()) != _LEASE_INPUT["tasks.md"] or digest(new.encode()) != _LEASE_OUTPUT:
        return False
    if not _lease_packet(before, left, _LEASE_INPUT):
        return False
    if not _lease_packet(after, right, {**_LEASE_INPUT, "tasks.md": _LEASE_OUTPUT}):
        return False
    if any(before[_LEASE_DIR + key] != after[_LEASE_DIR + key]
           for key in _LEASE_INPUT if key != "tasks.md"):
        return False
    check = "1.1 Verify owner source acceptance for this exact revision before applying its allocation."
    return (not tasks(old) and tasks(new) == [(" ", check)]
            and new.replace("- [ ] " + check + "\n\n", "", 1) == old)


def tasks_preserved(old, new):
    original = tasks(old)
    if not original or original != tasks(new):
        return False
    # A single ownership paragraph can govern a whole group of deferred tasks.
    if any(state == "~" for state, _ in original):
        def responsibilities(text):
            # Preserve where each shared declaration occurs in the list.
            return [entry for entry in _entries(text)
                    if RESPONSIBILITY.search("\n".join(entry))
                    or any((m := TASK.match(line)) and m[1] == "~" for line in entry)]

        if responsibilities(old) != responsibilities(new):
            return False
    # The governed wrapper scans raw, column-zero markers even in examples.
    # A formatting-only edit must not change its decision either.
    def held(text):
        return any(line.startswith("- [ ]") for line, _ in split_keepends(text))

    return held(old) == held(new)


def trace(path, old, new, report):
    try:
        before = sections(old)
        after = before if old == new else sections(new)
    except ValueError as exc:
        report["blocks"].append([path, str(exc)])
        return
    if (old and not before) or (new and not after):
        report["blocks"].append([path, "No traceable requirements"])
    for key in sorted(before.keys() | after.keys()):
        a, b = before.get(key), after.get(key)
        kind = "scenario" if key[1] else "requirement"
        if not b:
            status = "missing"
        elif not a:
            status = "added"
        elif a["sha256"] == b["sha256"] and a["operation"] == b["operation"]:
            status = "unchanged"
        else:
            status = "edited"
        record = {"path": path, "requirement": key[0], "scenario": key[1],
                  "kind": kind, "status": status, "before": a, "after": b}
        report["trace"].append(record)
        if status == "missing":
            report["blocks"].append([path, f"Missing {kind}: {key[1] or key[0]}"])
        elif status != "unchanged":
            reason = f"{status} {kind}: {key[1] or key[0]}"
            prior_operation = a["operation"] if a else None
            if prior_operation != b["operation"]:
                reason += f" (operation {prior_operation} to {b['operation']})"
                if b["operation"] == "REMOVED" or not b["operation"]:
                    report["blocks"].append([path, reason])
                    continue
            if a and a["signals"] != b["signals"]:
                reason += " (obligation, authority, literal or quantity signals differ)"
            report["review"].append([path, reason])


def _entries(text):
    """Group visible prose and list items before looking for a decision.

    A ruling may follow the approved head or owner, or occur in an indented
    paragraph or sublist. Keep those lines with their parent item.
    """
    entry = []
    indent = None
    previous = 0
    for number, line in visible_lines(text):
        if not line.strip():
            continue
        marker = LIST_ITEM.match(line)
        nested = indent is not None and len(line) - len(line.lstrip()) > indent
        if entry and not nested and (marker or number > previous + 1
                                     or re.match(r"^#{1,6}\s", line)
                                     or line.rstrip() == "---"):
            yield entry
            entry = []
            indent = None
        if not entry and marker:
            indent = len(marker[1])
        entry.append(line)
        previous = number
    if entry:
        yield entry


def approval_records(text: str, path: str = "") -> list[str]:
    """Keep entire decision-bearing items, wherever the index links them."""
    records = []
    in_index = False
    for entry in _entries(text):
        body = "\n".join(entry)
        if re.match(r"^#{1,2}\s", entry[0]):
            in_index = entry[0].strip().casefold() == "## openspec records"
        # Linked records occur in other README sections as well. Do not turn
        # unrelated installation prose about approvals into frozen evidence.
        index_item = path == "README.md" and (
            in_index or LIST_ITEM.match(entry[0]) or "openspec/changes/" in body)
        if (any(AUTHORITY.match(line.lstrip()) for line in entry)
                or DECISION.search(body)
                or (path.endswith("/tasks.md") and RULING.search(body))
                or (index_item and (RULING.search(body) or INDEX_DECISION.search(body)))):
            records.append(body)
    return records


def _evidence(text, path, *, added=False):
    # The lifecycle reader examines the *raw* window, even inside fences.
    headers = [line for line, _ in split_keepends(text)[:STATUS_SCAN_LINES]
               if line.startswith(("Ratified:", "Ratified by:"))]
    status = parse_status(text)
    if added and (status or "").casefold() == "draft":
        status = None
    return status, headers, approval_records(text, path)


def draft(text: str) -> bool:
    """Require the visible draft and the effective lifecycle status to agree."""
    statuses = [(number, line) for number, line in visible_lines(text)
                if line.casefold().startswith("status:")]
    if len(statuses) != 1 or statuses[0][0] > STATUS_SCAN_LINES:
        return False
    status, citations, records = _evidence(text, "proposal.md")
    return (status == parse_status(statuses[0][1]) and (status or "").casefold() == "draft"
            and not citations and not records)


def _text(snapshot, root, path):
    if path not in snapshot["files"]:
        return ""
    if path == "README.md" and "readme" in snapshot:
        return snapshot["readme"]
    return (root / path).read_bytes().decode()


def metadata(path, old, new, editable, report, *, new_packet=False):
    try:
        # None denotes an absent Git path. Empty content is a broken prior record.
        prior = read_packet(old) if old is not None else None
        revised = read_packet(new)
    except PacketMetadataError as exc:
        report["blocks"].append([path, f"Invalid packet metadata: {exc}"])
        return
    if not editable:
        report["blocks"].append([path, "Approval-bound or unclassified metadata changed"])
    if not revised.get("origin"):
        report["blocks"].append([path, "Missing provenance"])
    if prior is None:
        if not new_packet:
            report["blocks"].append([path, "Existing packet has no metadata to project"])
        if {"approved_by", "approved_on"} & revised.get("origin", {}).keys():
            report["blocks"].append([path, "New origin asserts approval without prior evidence"])
    else:
        # A decoded equality alone could mask comments, scalar types or reflow.
        projected = re.sub(r"(?m)^(origin|related)(?=[ \t]*:)", r"x-\1", old)
        if prior != revised or new != projected:
            report["blocks"].append([path, "Provenance, links or original bytes changed"])


def compare(before, after, left: Path, right: Path, *, origin=None):
    """All tracked files participate, even outside the OpenSpec directory."""
    report = {"blocks": [], "review": [], "trace": [], "changes": [], "diff": []}
    a, b = before["files"], after["files"]
    for path in sorted(a.keys() | b.keys()):
        packet = PACKET.fullmatch(path)
        history = path.startswith("openspec/changes/archive/")
        spec = None if history else SPEC.fullmatch(path)
        if spec and not spec["capability"]:
            # Both CLIs ignore a loose spec.md directly under specs/.
            report["blocks"].append([path, "Missing capability directory for CLI validation coverage"])
        if spec and any(part.startswith(".") for part in PurePosixPath(path).parts):
            # --all emits one receipt for the whole change. A visible sibling
            # can pass even when discovery skips this delta entirely.
            report["blocks"].append([path, "Hidden path excluded from CLI validation coverage"])
        changed = a.get(path) != b.get(path)
        if not changed and not spec:
            continue
        if changed:
            report["changes"].append({"path": path, "before": a.get(path), "after": b.get(path)})
            if path not in b or history or (path in a and a[path]["mode"] != b[path]["mode"]):
                report["blocks"].append([path, "Deletion, history edit or mode change"])
            if history or not (spec or packet or path == "README.md" and path in a):
                report["blocks"].append([path, "Protected customization or evidence"])
                if path != "README.md":
                    continue
            if packet and packet[2] not in (".openspec.yaml", "tasks.md", "proposal.md",
                                            "design.md") and not spec:
                report["blocks"].append([path, "Protected supporting document or packet file"])
                continue
        old = _text(before, left, path)
        new = _text(after, right, path)
        if spec:
            trace(path, old, new, report)
        if not changed:
            continue
        report["diff"].extend(difflib.unified_diff(
            old.splitlines(True), new.splitlines(True), "a/" + path, "b/" + path))
        report["review"].append([path, "Inspect full file diff including text outside headings"])
        if (path.endswith(".md") and
                _evidence(old, path) != _evidence(new, path, added=path not in a)):
            report["blocks"].append([path, "Ratification or approval evidence changed"])
        if not packet:
            continue
        proposal = PurePosixPath("openspec", "changes", packet[1], "proposal.md")
        # Only a wholly new packet may establish draft status in the revised tree.
        new_packet = not (left / proposal.parent).exists()
        base = right if new_packet else left
        editable = (base / proposal).is_file() and draft((base / proposal).read_text())
        if not editable:
            report["review"].append([path, "Existing authority or status needs independent review"])
        if packet[2] == ".openspec.yaml":
            metadata(path, old if path in a else None, new, editable, report,
                     new_packet=new_packet)
        elif packet[2] == "tasks.md":
            if path in a and not tasks_preserved(old, new):
                if editable and _lease_handoff_transition(
                        path, old, new, a, b, left, right, origin):
                    report["review"].append([
                        path, "Review the new unchecked owner verification. Prior source acceptance does not transfer."
                    ])
                else:
                    report["blocks"].append([path, "Unverifiable tasks or changed task identity or state"])
        elif packet[2] in ("proposal.md", "design.md"):
            if path in a or not editable:
                report["blocks"].append([path, "Existing decision or unverified new approval"])
    if not report["trace"]:
        report["blocks"].append(["openspec", "No traceable active corpus"])
    return report
