"""Shared read boundary for OpenSpec change metadata, never support manifests."""

from pathlib import Path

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
    # PyYAML can raise a native constructor error for invalid timestamps.
    except (StrictFrontMatterError, ValueError, OverflowError) as exc:
        raise PacketMetadataError(str(exc)) from exc
    if not isinstance(packet, dict):
        raise PacketShapeError(packet)
    for key in ("origin", "related"):
        alternate = "x-" + key
        if alternate in packet:
            if key in packet:
                raise PacketMetadataError(f"both {key} and {alternate} were declared")
            packet[key] = packet.pop(alternate)
    if "origin" in packet and not isinstance(packet["origin"], dict):
        raise PacketMetadataError("origin must be a mapping")
    return packet
