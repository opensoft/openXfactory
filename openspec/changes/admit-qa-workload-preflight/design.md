# QA workload preflight design

## Context

The clearing register has distinct operations for runner diagnostics and
deliberation. This delta adds a project preflight with a read-only application
check. The separate station-preflight proposal concerns a dedicated station
pool and has a different input and receipt contract. Assign the new registry
revision from the integration base when this change is realized.

## Goals / Non-Goals

Use an already enrolled OmniWorker on the artifact lane. Return evidence about
the approved private QA route and browser-session readiness. Operator sign-in
remains manual. The scope excludes account state changes, document fixtures,
application transactions and repository writes.

## Decisions

1. The portfolio remains the request origin. The hosted clearing step verifies
   the operator's approved job, the authenticated caller and the exact private
   workload binding. The binding supplies the immutable probe digest, worker,
   permitted request and expiry. Caller inputs provide correlation and select
   an already admitted workload.
2. A single-use admission links the approval, workload identity and digest,
   and runner. Reject expired, replayed, unmatched and unapproved requests
   before allocating the worker. A hosted transport principal can forward
   the request while preserving its authenticated portfolio origin.
3. The worker uses the existing artifact-only lane and the reviewed probe
   entry point. It checks its enrolled identity and executes the one allowed
   DNS and HTTPS metadata read. The worker receives zero token scopes,
   references zero secrets and performs zero repository checkouts. Limit the
   run to five minutes and dispose of any temporary files.
4. A service process or a browser process listing alone cannot establish a
   usable interactive session. Record an unavailable browser session if the
   worker cannot attest readiness through the approved local capability.
   The hosted finalizer validates a bounded receipt before publishing it
   to the portfolio. That receipt carries DNS, TLS and browser status and
   records that no fixture was sent. It conveys no test or release verdict.

## Risks / Trade-offs

The approved service runner may lack an interactive session. Its HTTPS result
can still be recorded, and the finalizer reports the complete preflight as
incomplete until the browser requirement passes. The trusted transport and
its origin verification must be exercised end to end before the route is
enabled. An unrelated host diagnostic does not establish that behavior.

## Migration Plan

Review and land the OpenSpec delta. Publish its canonical implementation
and re-vendor that released pin into the existing clearing workflow. Install
only the private binding on the consumer side. Deploy with the preflight
disabled until admission and receipt verification pass. Disable the consumer
binding to withdraw the route. Run one approved request with the initiating
desktop's remote client closed and verify the linked receipt.
