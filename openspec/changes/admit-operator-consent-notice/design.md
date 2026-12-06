## Context

The closed clearing boundary owns admissible operations, provider-resolved
facts, and correlated records. Existing preflight and browser acceptance
operations concern worker evidence. A notice about a paused workload is
neither worker evidence nor acceptance. It does not select or contact a
runner.

## Goals / Non-Goals

**Goals:** Define one hosted-only, default-disabled notice operation that
can tell the designated operator about a verified pause without moving the
workload forward.

**Non-Goals:** No live register or workflow edit in this draft. No worker
selection, dispatch, browser launch, device authorization, release verdict,
public recipient directory, or notification transport implementation.

## Decisions

1. Resolve the producer, workload and run through the admitted artifact
   provider. Require a reviewed source and producer identity, exact
   artifact digest, reset or attempt identity, expected consent class,
   verified routine checks and cleanup, and an unstarted attended flow.
   Resolve and verify the current hold or admission conditions independently.
   A caller's claimed identity, hold or digest is not authoritative.
2. Use a hosted-only disposition with no lane, host or worker selection.
   If the register shape cannot express that restriction, realize it in a
   separately reviewed schema change. Do not use a dummy or fallback runner.
3. Resolve one authorized operator and private destination from the
   consumer's private policy. No free-form text, endpoints, recipient
   overrides, logs, secrets, links to sign-in, or device codes travel in
   this operation. Delivery is limited to a fixed message with an opaque
   correlation reference and a known consent class.
4. Atomically reserve an immutable notice key before sending. The key binds
   workload source, reset and consent class so reruns cannot resend the
   same pause. Record authenticated origin, refusal or delivery disposition,
   and safe correlation in internal governance. Do not publicly expose the
   operator identity or provider state.
5. Keep `needs-operator` after notification. Delivery is not approval. The
   separately authorized attended path alone can start a fresh prompt and
   verify consent, returned identity and teardown. It emits its own evidence.

## Risks / Trade-offs

- Misbound or stale pause: enforce source bytes, independent producer,
  freshness and hold checks before looking up a delivery target.
- Duplicate or uncertain delivery: refuse replay and reconcile against the
  reserved key instead of automatically sending a second notice.
- Notification as an accidental execution route: no runner, workflow
  dispatch, callback or resume token is part of this operation.

## Migration Plan

Review and ratify this proposal. A later, independently reviewed realization
must update the canonical register and its closed-set checks together, then
pin matching bytes in the private consumer. Delivery stays disabled until
the producer scope, recipient binding, atomic deduplication and a safe
notification-only proof are separately approved. Removing or disabling the
route does not change release or workload authority.

## Open Questions

- Which producer evidence envelope and maximum checkpoint age ratify the
  pause without creating a second acceptance vocabulary?
- How should the hosted-only disposition compose with the existing register
  and refusal record without permitting any execution lane?
