"""Shared read boundary for OpenSpec change metadata, never support manifests."""

# The CLI puts scripts/ on sys.path. Library callers import scripts.doc_health.
if __package__ == "doc_health":
    from frontmatter_strict import StrictFrontMatterError, strict_load
else:
    from ..frontmatter_strict import StrictFrontMatterError, strict_load


class PacketMetadataError(ValueError):
    """The packet cannot be interpreted without losing evidence."""


class PacketShapeError(PacketMetadataError):
    """A present YAML document has no top-level mapping."""

    def __init__(self, value):
        self.kind = "an empty document" if value is None else f"a {type(value).__name__}"
        super().__init__(
            f"parses as {type(value).__name__} and a change packet is a MAPPING")


def read_packet(text: str) -> dict:
    """Resolve top-level extension aliases without changing stored declarations."""
    try:
        packet = strict_load(text, ".openspec.yaml")
    except StrictFrontMatterError as exc:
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
