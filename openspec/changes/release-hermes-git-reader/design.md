# Design

## Context

The published inventory includes both Hermes validator modules. On the local base `9a24d2cb` the v4.9 verifier passed. It rejected a synthetic reader change for `content.py` and the combined reader and timeout candidate for both `content.py` and `release.py`. The prior annotated tag resolves locally to `149a68990fe054b89def7ab92187e413d5a5b86a`. Re-establish all three facts at realization. See [proposal](proposal.md).

## Goals / Non-Goals

Make an exact listing the source of truth on each read. Keep the timeout work separable and respect the existing CLI deadline. No new schema version, new finding vocabulary, domain checkout changes or edits to existing release inventories are planned. The doc-health experiment, #1431 and the five proposed Hermes evidence rows are separate.

## Decisions

1. Treat zero bytes from a successful literal query as the sole absence result. Validate the entry framing before decoding metadata or reading the blob. Filtering empty records would discard evidence of malformed output. Keep the distinct inventory-path error and test both direct and release-facing callers.
2. Limit reuse to the validated lookup context for a single commit source. Recheck store availability, commit, path and blob on each access. Caching bytes or negative answers could conceal a later read failure. Increasing timeouts would leave redundant work in place.
3. Prepare a compatible successor only after a fresh comparison shows all valid consumer behavior is preserved. A newly rejected valid shape requires a fresh compatibility decision. Editing a published inventory would sever its association with its own commit.
4. Use the current inventory schema and builder. Include the complete governed surface. Build from a clean materialization of the reviewed files, reading working-tree bytes and executable bits. Independently verify raw committed Git blob digests and modes after committing. Require bytewise path ordering and no self-entry or release-commit field. Keep release evidence outside the inventory when it would introduce a circular dependency.

## Risks / Trade-offs

- Stale release number or competing cut → serialize after rebase and check inventories, current tags and outstanding publication obligations independently of promotion validation.
- A replacement commit changes the bytes under review → repeat qualification and independent review on that commit before tagging.
- Missing domain history → require all five mapped, published domain commits from the versioned inventory and block on unavailable objects. Keep LegalxFactory excluded as specified there. Use an existing local read-only mapping for codeXfactory.
- A local performance result may depend on machine load → repeat the unchanged timed checks with recorded runner conditions. If the optimization fails, separate it and requalify the precise reduced candidate.

## Migration Plan

Follow the release sequence in `docs/contract-versioning-policy.md`. Recheck main, tag ownership, scope and compatibility before allocating a number. Build and verify a single candidate. Require authorized landing and publication separately. Consumers remain on their existing pins until their own decisions. If a gate fails before publication, stop the cut. If a published defect is found, preserve the tag and prepare a corrective successor. Never retarget an annotated tag.

## Open Questions

Which exact integration commit, version, release owner and independent reviewer will be recorded at realization? Is there a competing cut or a newly expanded regression inventory at that point?
