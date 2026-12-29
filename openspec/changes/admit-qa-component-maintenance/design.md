## Context

A QA worker has an interactive browser side and a separate protected updater. The browser workload is allowed to use an enrolled component. It cannot grant authority to replace that component. Operator sign-in to the endpoint management service belongs to bootstrap, outside clearing.

## Goals and non-goals

Limit the pilot to the existing QA Portfolio issuer and a single explicitly enrolled worker. Provide no generic machine management, arbitrary executable delivery, discovery, access delegation or privilege changes. Do not broaden any existing browser operation. Neither a browser test nor a successful endpoint install implies maintenance authorization.

## Decisions

1. Resolve the component, release, workflow revision, runner, enrolled trust roots, before and after inventories and allowed changed paths in protected policy. The caller supplies an opaque approved request reference only. The profile is enrolled independently of the request. A changed clearing workflow requires a newly bound release and review.
2. Require distinct release, human approval and scheduler signing authorities. The two per-job signed statements agree on the job, target, workflow, release, verb, nonce and validity interval. Allow at most 15 minutes. Revalidate the reservation during execution. A replay or an unknown issuer fails before mutation.
3. Block new admissions, drain active browser jobs and acquire a single exclusive lock. All browser readers hold the same shared lock for their full lifetime and reject unresolved state. Recheck the closed origin desktop client and measure the full reviewed baseline under the lock before any component write. Reject unapproved changes to any file. Only the protected worker can perform a fixed local transition. The runner does not receive an administrative token, filesystem path, program or script. A request cannot select its own worker.
4. Bind an independent installed-tree measurement and worker health observation to a fresh per-attempt challenge. Start a monotonic timer before publishing the challenge. Require the signed response before 30 seconds elapse. Repeat the observation under exclusive access at resume. Missing or mismatched evidence leaves the worker held. A runtime crash also leaves the hold in place. Reconcile the observed state and the two control-plane pins under a separate, freshly authorized resume operation before allowing a browser job.
5. Return only the bounded outcome, job and target identifiers, release and inventory digests, member count and evidence references. The finalizer verifies the correlation independently. Withhold success if any observation is absent, stale, ambiguous or contradictory.

## Recovery and rollout

Use a distinct authorization and new nonce to restore the known baseline after an interrupted transaction. Refuse to overwrite unexpected content. Require a separately signed reverse transition after commit. Keep the operation disabled outside the selected QA worker and during any provider or consumer version mismatch. No automatic retry follows an uncertain result. A later read-only browser receipt is separate evidence.

## Open questions

The operator must identify the protected scheduler and independent measurement service for the pilot. The consuming assembly must establish how it will atomically hold all browser admissions and attest that the desktop client is closed at the origin. Resolve these before enabling the operation.
