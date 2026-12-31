"""Shared reader for OpenSpec packets and their staging provenance."""

from collections.abc import Iterable, Iterator
import hashlib
import io
from itertools import chain
import json
from pathlib import Path, PurePosixPath
import re
import tarfile

from . import recorded_rel
from .lines import split_keepends
from .release_tag_publication import _fence_state

# The CLI puts scripts/ on sys.path. Library callers import scripts.doc_health.
if __package__ == "doc_health":
    from frontmatter_strict import CEILING_BYTES, StrictFrontMatterError, strict_load
else:
    from ..frontmatter_strict import CEILING_BYTES, StrictFrontMatterError, strict_load


class PacketMetadataError(ValueError):
    """The packet cannot be interpreted without losing evidence."""


class PacketShapeError(PacketMetadataError):
    """A present YAML document has no top-level mapping."""

    def __init__(self, value):
        self.kind = "an empty document" if value is None else f"a {type(value).__name__}"
        super().__init__(
            f"parses as {type(value).__name__} and a change packet is a MAPPING")


def packet_text(path: Path) -> str:
    """Bound the original UTF-8 bytes before any text-mode newline conversion."""
    # Keep I/O and decoding errors distinct for the former-ID ownership sweep.
    with path.open("rb") as stream:
        raw = stream.read(CEILING_BYTES + 1)
    if len(raw) > CEILING_BYTES:
        raise PacketMetadataError(
            f"{path.name} exceeds the {CEILING_BYTES}-byte ceiling")
    return raw.decode("utf-8")


def read_packet(text: str) -> dict:
    """Resolve top-level extension aliases without changing stored declarations."""
    try:
        packet = strict_load(text, ".openspec.yaml")
    # Explicit YAML tags can raise native constructor errors, even for
    # short scalars. Callers distinguish live errors from unreadable history.
    except (StrictFrontMatterError, ValueError, TypeError, LookupError,
            AttributeError, OverflowError, RecursionError) as exc:
        raise PacketMetadataError(str(exc)) from exc
    if not isinstance(packet, dict):
        raise PacketShapeError(packet)
    # SafeLoader may construct a boolean, date or null even for a scalar
    # whose source text looks like a field name. Retention and disposition
    # must agree with the packet reader about which keys are declarations.
    if not all(isinstance(key, str) for key in packet):
        raise PacketMetadataError("packet keys must be strings")
    for key in ("origin", "related", FORMER_IDS_KEY):
        alternate = "x-" + key
        if alternate in packet:
            if key in packet:
                raise PacketMetadataError(f"both {key} and {alternate} were declared")
            packet[key] = packet.pop(alternate)
    if "origin" in packet and not isinstance(packet["origin"], dict):
        raise PacketMetadataError("origin must be a mapping")
    if not all(isinstance(key, str) for key in packet.get("origin", {})):
        raise PacketMetadataError("origin keys must be strings")
    return packet


# THE CHANGE-ID GRAMMAR, SPELLED ONCE. Both the path-traversal guard below and
# `ratifying_commit`'s own argument check carried this pattern inline, and
# `former_id_problems` needed a third copy to say what a declared former
# identity may name. Three copies of the rule that decides how this estate
# ADDRESSES a packet is the defect `add-declared-former-id` is about, in
# miniature, so the pattern is named here and the copies are gone.
CHANGE_ID_RE = re.compile(r"[A-Za-z0-9][A-Za-z0-9._-]*")

# THE ONE SEGMENT UNDER `openspec/changes/` THAT IS NOT A PACKET. It matches
# `CHANGE_ID_RE` like any other slug, so the grammar alone never rules it out
# and every reader that resolves an id has to rule it out by name. Hoisted
# here beside the pattern for the reason the pattern itself was hoisted: the
# declaration and the walk that consumes it cannot be allowed to disagree
# about what a change id is.
RESERVED_CHANGE_ID = "archive"


FORMER_IDS_KEY = "former_ids"


def former_id_problems(change: str, packet: dict | None) -> list[str]:
    """The shape refusals over a packet's `former_ids:` — empty when the
    declaration is well formed, and empty when there is none.

    Seven refusals, each named in `release-realization` § "A moved packet
    declares the identity it was ratified under" or in this packet's own
    tasks:

    * the key declared INSIDE `origin:` rather than beside it — the position
      is normative, for the freeze reason the section header states;
    * a scalar (or a mapping) where a SEQUENCE is required;
    * an entry that is not a change id by the grammar `ratifying_commit`
      enforces;
    * an entry naming `RESERVED_CHANGE_ID` — the `archive` segment is not a
      packet, and the grammar cannot refuse it because it is a lawful slug;
    * an entry equal to the packet's OWN id — a packet cannot be the move of
      itself, and the archive relocation, which preserves the id, is the one
      move that is never declared;
    * a duplicate entry — an identity is declared once;
    * (reported by `append_only_problems`, not here) a list that rewrites what
      an earlier commit established.

    WHAT IS DELIBERATELY NOT REFUSED HERE. An entry naming an id that does not
    resolve anywhere in this corpus is NOT a shape defect: the whole point of
    a former identity is that the id it names no longer stands as a directory.
    Whether the commit that ADDED the entry was entitled to add it is the
    landing validator's question and needs a commit range, which this reader
    does not have.
    """
    problems: list[str] = []
    if not isinstance(packet, dict):
        return problems
    origin = packet.get("origin")
    if isinstance(origin, dict):
        for key in (FORMER_IDS_KEY, "x-" + FORMER_IDS_KEY):
            if key not in origin:
                continue
            problems.append(
                f"{change}: `{key}:` is declared INSIDE `origin:`. It "
                f"is a TOP-LEVEL SIBLING of `origin:` and never a member of it — "
                f"the origin declaration is frozen at ratification, so a member "
                f"would make every lawful move a mutation of a frozen "
                f"declaration and would need a disposition for each one")
    if FORMER_IDS_KEY not in packet:
        return problems
    declared = packet[FORMER_IDS_KEY]
    if not isinstance(declared, list):
        problems.append(
            f"{change}: `{FORMER_IDS_KEY}:` is {type(declared).__name__} "
            f"({declared!r}), and a SEQUENCE of change ids is required — a "
            f"packet may move more than once, so the declaration is a list "
            f"ordered oldest first even when it carries one entry")
        return problems
    seen: dict[str, str] = {}
    for index, entry in enumerate(declared):
        where = f"`{FORMER_IDS_KEY}[{index}]`"
        if not isinstance(entry, str) or not entry.strip():
            problems.append(
                f"{change}: {where} is {entry!r}, and an entry names a "
                f"CHANGE ID — a non-empty string matching "
                f"`{CHANGE_ID_RE.pattern}`")
            continue
        if not CHANGE_ID_RE.fullmatch(entry):
            problems.append(
                f"{change}: {where} names {entry!r}, which is not a change "
                f"id by the grammar this estate resolves a packet with "
                f"(`{CHANGE_ID_RE.pattern}`). An entry names an ID and never "
                f"a PATH: the path is derived from the id, at a ref as well "
                f"as in the working tree")
            continue
        if entry == RESERVED_CHANGE_ID:
            problems.append(
                f"{change}: {where} names {entry!r}, which is the RESERVED "
                f"segment `openspec/changes/{RESERVED_CHANGE_ID}/` and never "
                f"a packet. It matches the id grammar like any other slug, so "
                f"the pattern above cannot refuse it and this arm must — "
                f"`active_change_dir` already reserves it by name, and no "
                f"resolution of an identity to a path can return anything "
                f"for it, so the entry would stand as a declared lineage "
                f"that every reader answers with silence")
            continue
        if entry == change:
            problems.append(
                f"{change}: {where} names the packet's OWN id, which is a "
                f"claim to have been moved from itself. The archive "
                f"relocation to "
                f"`openspec/changes/archive/<YYYY-MM-DD>-{change}/` PRESERVES "
                f"the id and is never a declared move")
            continue
        if entry in seen:
            problems.append(
                f"{change}: {where} repeats {entry!r}, already declared at "
                f"{seen[entry]} — an identity is declared ONCE, and a list "
                f"that names one twice cannot say how many times the packet "
                f"moved")
            continue
        seen[entry] = where
    return problems


STAGED_ID_RE = re.compile(r"^[A-Za-z0-9_.-]+:staging:[a-z0-9][a-z0-9-]*$")
_STAGING_HEADER = "Staging ID:"
_FRAGMENT = re.compile(r"(.+?)[ \t]+\(fragment [1-9][0-9]*\)")


def _header_value(text: str) -> str:
    value = text.strip()
    if len(value) >= 2 and value.startswith("`") and value.endswith("`"):
        return value[1:-1]
    return value


def verified_bundle_members(directory: Path, manifest: dict) -> dict[str, bytes]:
    """Read the exact compressed bytes we checked. Never extract to disk."""
    bundle = directory / "supporting-docs.tar.gz"
    if bundle.is_symlink() or not bundle.is_file():
        raise PacketMetadataError(f"missing or unsafe support bundle: {bundle}")
    try:
        raw = bundle.read_bytes()
        record = manifest.get("bundle")
        if (not isinstance(record, dict) or record.get("path") != bundle.name
                or hashlib.sha256(raw).hexdigest() != record.get("sha256")):
            raise PacketMetadataError(f"bundle checksum mismatch: {bundle}")
        with tarfile.open(fileobj=io.BytesIO(raw), mode="r:gz") as archive:
            return _checked_members(archive, manifest.get("files"))
    except (tarfile.TarError, OSError, EOFError) as exc:
        raise PacketMetadataError(f"unreadable support bundle {bundle}: {exc}") from exc


def _checked_members(archive: tarfile.TarFile, files) -> dict[str, bytes]:
    # Normalize historical Windows inventory keys. Tar names are always POSIX.
    if not isinstance(files, list):
        raise PacketMetadataError("missing bundle member inventory")
    expected = {}
    for entry in files:
        name = recorded_rel(entry.get("path")) if isinstance(entry, dict) else None
        if not isinstance(name, str) or name in expected:
            raise PacketMetadataError("invalid or duplicate bundle member record")
        expected[name] = entry.get("sha256")
    members = {}
    for member in archive:
        path = PurePosixPath(member.name)
        if (not member.isfile() or path.is_absolute() or ".." in path.parts
                or member.name in members or member.name not in expected):
            raise PacketMetadataError(f"unsafe or unexpected archive member: {member.name}")
        stream = archive.extractfile(member)
        if stream is None:
            raise PacketMetadataError(f"unreadable archive member: {member.name}")
        with stream:
            data = stream.read()
        if hashlib.sha256(data).hexdigest() != expected[member.name]:
            raise PacketMetadataError(f"bundled file checksum mismatch: {member.name}")
        members[member.name] = data
    if members.keys() != expected.keys():
        raise PacketMetadataError("bundle member inventory mismatch")
    return members


def _draft_predecessor(arrival, root: Path, tip: str, target: str,
                       evidence: dict[str, bytes]) -> tuple[str, str]:
    """Prove one whole packet move carrying the exact support we are reading."""
    dest = f"openspec/changes/{target}"
    log = arrival._run(root, "log", "--full-history", "--no-renames",
                       "--diff-filter=A", "--format=%H", "--end-of-options", tip,
                       "--", f"{dest}/{next(iter(evidence))}")
    commits = (log or "").split()
    if len(commits) != 1:
        raise PacketMetadataError(f"no unique committed support arrival at {target}")
    commit = commits[0]
    parents = arrival.commit_parents(root, commit)
    if not parents or len(parents) != 1:
        raise PacketMetadataError(f"no unique parent for the support arrival at {target}")
    parent = parents[0]
    diff = arrival.diff_at(root, parent, commit)
    before = arrival.packet_dirs_at(root, parent)
    after = arrival.packet_dirs_at(root, commit)
    if diff is None or before is None or after is None:
        raise PacketMetadataError(f"unreadable support move at {commit}")
    sources = [src for src, dst in arrival.relocations_at(diff, before, after) if dst == dest]
    if len(sources) != 1 or arrival.is_archived_dir(sources[0]):
        raise PacketMetadataError(f"no unique active packet moved to {target}")
    source = sources[0]
    for leaf, expected in evidence.items():
        old, new = f"{source}/{leaf}", f"{dest}/{leaf}"
        if ((old, new) not in diff.renames
                or arrival._git_show_bytes(root, parent, old) != expected
                or arrival._git_show_bytes(root, commit, new) != expected):
            raise PacketMetadataError(f"support {leaf} differs from the move to {target}")
    identity = arrival.change_id_of_dir(source)
    inherited = arrival.declared_at(root, parent, source, identity)
    if any(arrival.ever_ratified(root, commit, name) for name in [*inherited, identity]):
        raise PacketMetadataError(f"ratified move from {identity} requires former_ids")
    return identity, parent


def _draft_slot(arrival, root: Path, old: str, lineage: list[str], leaf: str) -> int:
    """The undeclared name follows exactly the IDs it already carried on departure."""
    source = f"openspec/changes/{old}"
    log = arrival._run(root, "log", "--full-history", "--no-renames",
                       "--diff-filter=D", "--format=%H", "HEAD", "--", f"{source}/{leaf}")
    commits = (log or "").split()
    if len(commits) != 1:
        raise PacketMetadataError(f"no unique committed support arrival from {old}")
    parents = arrival.commit_parents(root, commits[0])
    if not parents or len(parents) != 1:
        raise PacketMetadataError(f"no unique parent for the support departure from {old}")
    inherited = arrival.declared_at(root, parents[0], source, old)
    slot = len(inherited)
    if slot >= len(lineage) or lineage[:slot] != inherited:
        raise PacketMetadataError(f"support move from {old} contradicts declared lineage")
    return slot


def _prove_draft_moves(change_dir: Path, old: str, lineage: list[str],
                       evidence: dict[str, bytes]) -> None:
    # Imported only on this exceptional path. The landing validator itself
    # loads proposal-support and uses this module's declaration reader.
    if __package__ == "doc_health":
        import former_id_arrival as arrival
    else:
        from .. import former_id_arrival as arrival
    root = change_dir.parents[2]
    try:
        if arrival._run(root, "rev-parse", "--is-shallow-repository") != "false\n":
            raise PacketMetadataError("complete Git history required to prove a draft support move")
        # Declarations can precede a later, ordinary draft move. Locate the
        # next known identity before proving every hop back to the source.
        slot = _draft_slot(arrival, root, old, lineage, next(iter(evidence)))
        new = lineage[slot]
        tip = "HEAD"
        seen = set()
        while new != old:
            if new in seen:
                raise PacketMetadataError(f"ambiguous draft support move at {new}")
            seen.add(new)
            new, tip = _draft_predecessor(arrival, root, tip, new, evidence)
            if new in lineage:
                raise PacketMetadataError(f"draft support proof crosses declared identity {new}")
        lineage.insert(slot, old)
    except (OSError, UnicodeError, arrival.ArrivalCannotRun, arrival.support.FormerIdError) as exc:
        raise PacketMetadataError(f"cannot prove draft support move: {exc}") from exc


def check_transition_lineage(change_dir: Path, inner: dict, packet: dict | None, *,
                             outer: dict | None = None, embedded: bytes | None = None) -> None:
    """Use one lineage check before packaging and when replaying a sealed move."""
    change = change_dir.name
    problems = former_id_problems(change, packet)
    if problems:
        raise PacketMetadataError("; ".join(problems))
    lineage = [*(packet or {}).get(FORMER_IDS_KEY, []), change]
    transitioned = inner.get("change_id")
    packaged = outer.get("change_id") if outer is not None else change
    for value in (transitioned, packaged):
        if (not isinstance(value, str) or not CHANGE_ID_RE.fullmatch(value)
                or value == RESERVED_CHANGE_ID):
            raise PacketMetadataError("missing or invalid support change_id")
    try:
        if packaged not in lineage:
            # The package itself moved. Bind both receipt and archive, not
            # just a name that could have been written after the rename.
            evidence = {leaf: (change_dir / leaf).read_bytes() for leaf in
                        ("supporting-docs.manifest.yaml", "supporting-docs.tar.gz")}
            _prove_draft_moves(change_dir, packaged, lineage, evidence)
        if transitioned not in lineage:
            leaf = "supporting-docs/manifest.yaml"
            raw = embedded if embedded is not None else (change_dir / leaf).read_bytes()
            _prove_draft_moves(change_dir, transitioned, lineage, {leaf: raw})
    except OSError as exc:
        raise PacketMetadataError(f"cannot read draft support evidence: {exc}") from exc
    if lineage.index(transitioned) > lineage.index(packaged):
        raise PacketMetadataError("support change_id precedes the transition")


def _packaged_transition(change_dir: Path, outer: dict, packet: dict | None
                         ) -> tuple[dict, dict[str, bytes]]:
    """Verify the public inventory and bind the bundled transition to its receipt."""
    members = verified_bundle_members(change_dir, outer)
    try:
        inner = json.loads(members["manifest.yaml"].decode("utf-8"))
    except (KeyError, ValueError, RecursionError) as exc:
        raise PacketMetadataError("missing or invalid packaged transition manifest") from exc
    fields = ("format_version", "origin", "origin_path",
              "source_revision", "transitioned_at", "notebook_workspace")
    if (not isinstance(inner, dict) or inner.get("format_version") != 1
            or any(inner.get(key) != outer.get(key) for key in fields)):
        raise PacketMetadataError("packaged transition manifest disagrees with receipt")
    check_transition_lineage(change_dir, inner, packet, outer=outer,
                             embedded=members["manifest.yaml"])
    return inner, members


def _snapshot_bytes(change_dir: Path, key: str, members: dict[str, bytes] | None) -> bytes:
    if members is not None:
        if key not in members:
            raise PacketMetadataError(f"Missing bundled staging snapshot {key}")
        return members[key]
    snapshot = change_dir / "supporting-docs" / key
    if (any(parent.is_symlink() for parent in snapshot.parents
            if parent.is_relative_to(change_dir))
            or snapshot.is_symlink() or not snapshot.is_file()):
        raise PacketMetadataError(f"Invalid staging snapshot for {key}")
    return snapshot.read_bytes()


def _snapshot_text(change_dir: Path, topic: str, entry: dict,
                   members: dict[str, bytes] | None) -> str:
    """Bind original bytes to the staging path and digest before reading headers."""
    name = recorded_rel(entry.get("path")) if isinstance(entry, dict) else None
    if (not isinstance(name, str) or Path(name).anchor or "\x00" in name
            or any(part in ("", ".", "..") for part in name.split("/"))
            or recorded_rel(entry.get("source_path")) != f"{topic}/{name}"
            or recorded_rel(entry.get("source_snapshot_path")) != f"source-snapshots/{name}"):
        raise PacketMetadataError(f"Inconsistent staging snapshot path for {name}")
    try:
        data = _snapshot_bytes(change_dir, f"source-snapshots/{name}", members)
        if hashlib.sha256(data).hexdigest() != entry.get("source_sha256"):
            raise PacketMetadataError(f"Staging snapshot checksum mismatch for {name}")
        # Every snapshot proves a move, but only root-level Markdown could
        # declare a staging ID in the original topic.
        return data.decode("utf-8") if "/" not in name and name.endswith(".md") else ""
    except (OSError, UnicodeError) as exc:
        raise PacketMetadataError(f"Unreadable staging snapshot {name}: {exc}") from exc


def _partial_staging_docs(change_dir: Path, manifest: dict | None, origin: dict,
                          members: dict[str, bytes] | None) -> Iterator[str]:
    """Read only snapshots of the same topic, bound to its recorded transition."""
    if not isinstance(manifest, dict) or manifest.get("format_version") != 1:
        return
    recorded = manifest.get("origin")
    if not isinstance(recorded, dict) or any(
            recorded.get(key) != origin.get(key) for key in ("kind", "id", "path")):
        return
    topic = recorded_rel(origin["path"])
    remaining = manifest.get("remaining_paths")
    entries = manifest.get("files")
    if (not isinstance(topic, str) or recorded_rel(manifest.get("origin_path")) != topic
            or not isinstance(remaining, list) or not remaining
            or not all(isinstance(path, str) and recorded_rel(path).startswith(topic + "/")
                       for path in remaining)
            or not isinstance(entries, list)):
        return
    for entry in entries:
        yield _snapshot_text(change_dir, topic, entry, members)


def has_packaged_support(change_dir: Path) -> bool:
    """Either half of an active package requires the complete receipt and bundle."""
    return any((change_dir / name).exists() or (change_dir / name).is_symlink()
               for name in ("supporting-docs.manifest.yaml", "supporting-docs.tar.gz"))


def verified_staging_id(folder: Path, change_dir: Path, manifest: dict | None,
                        origin: dict, *, packet: dict | None = None) -> str | None:
    """Replay a partial move from verified evidence, independent of checkout name."""
    members = None
    if has_packaged_support(change_dir):
        if (not manifest or (change_dir / "supporting-docs").exists()
                or (change_dir / "supporting-docs.manifest.yaml").is_symlink()):
            raise PacketMetadataError("Missing or ambiguous packaged transition manifest")
        manifest, members = _packaged_transition(change_dir, manifest, packet)
    moved = _partial_staging_docs(change_dir, manifest, origin, members)
    first = next(moved, None)
    if first is None:
        return staging_header_id(folder)
    header = staging_header_id(folder, moved_docs=chain((first,), moved))
    # Only the transition can attest that the original topic had no header.
    # Missing evidence is never permission to synthesize a new declaration.
    repository = manifest.get("headerless_staging_repository") if manifest else None
    if header is None and isinstance(repository, str):
        return f"{repository}:staging:{folder.name}"
    return header


def _live_staging_docs(folder: Path) -> Iterator[str]:
    for doc in folder.glob("*.md"):
        try:
            yield doc.read_text(encoding="utf-8")
        except (OSError, UnicodeError) as exc:
            raise PacketMetadataError(f"Unreadable staging document {doc.name}: {exc}") from exc


def _header_values(text: str) -> Iterator[str]:
    fence = None
    for line, _ in split_keepends(text):
        fence = _fence_state(line, fence)
        if fence is None and line.startswith(_STAGING_HEADER):
            yield line[len(_STAGING_HEADER):].strip()


def staging_header_id(folder: Path, *, moved_docs: Iterable[str] = ()) -> str | None:
    """Resolve real declarations and fragments across the original topic."""
    declarations = set()
    fragments = set()
    for text in chain(_live_staging_docs(folder), moved_docs):
        for raw in _header_values(text):
            fragment = _FRAGMENT.fullmatch(raw)
            if fragment:
                fragments.add(_header_value(fragment[1]))
            else:
                declarations.add(_header_value(raw))
    if len(declarations) > 1 or (fragments and fragments != declarations):
        raise PacketMetadataError("Conflicting or unconfirmed staging IDs")
    # A malformed or blank declaration must fail validation. Only absence
    # permits the transition to derive an ID from the directory name.
    return next(iter(declarations), None)
