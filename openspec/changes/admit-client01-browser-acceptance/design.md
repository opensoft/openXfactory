# Client 01 CPC browser acceptance design

## Context

The Portfolio's live CPC action reaches the enrolled OmniWorker through the
existing xFactory clearing workflow. Its approved workload only observes
readiness. The LedgerLinc harness already creates a synthetic fixture with a
unique reference and records its SHA-256. It can hold the processed fixture
for browser review before a Business Central draft exists.

## Goals

- Dispatch through the Portfolio to the existing CPC with Windows App closed
  on Eagle.
- Run on the manually authenticated CPC browser desktop, using the same UI
  that a LedgerLinc QA operator uses to accept a held invoice.
- Prove the draft remains open and link retrieval reproduces the original.

## Decisions

1. Keep browser acceptance separate from preflight. Use the same clearing
   workflow, existing runner group and exact enrolled device. Keep the
   Portfolio GitHub App as sole dispatch caller. Hosted admission consumes a
   matching approval with an expiry. The worker sees a fixed handler, its
   validated binding and the run reference.
2. Use the CPC's interactive session through an enrolled, immutable browser
   handler with a dedicated QA browser profile. Open the fixed LedgerLinc QA
   and Business Central environment pages. An operator completes sign-in
   manually on the CPC when required. The run status reports that checkpoint
   and pauses until the page establishes the QA operator's Client 01 context.
3. Stage via the isolated fixture issuer after the browser checkpoint. Bind
   the request id to one generated reference, original hash, currency and
   totals before the send, then wait for the exact held document. Keep the one fixture
   reservation across restarts. If the provider response is lost, reconcile
   against the scoped intake and held record before proceeding. Acceptance
   likewise pauses on ambiguity until the original draft can be located by
   reference. Require an explicit new approval for another fixture.
4. Use the visible LedgerLinc acceptance action and confirm the resulting
   Business Central draft through the visible QA company UI. Require the
   exact reference, one open draft, USD 83.27 and USD 0.00 tax for the baseline
   fixture. Open the draft's linked PDF and hash the bytes actually downloaded
   in the CPC browser, then remove the temporary download. Export only the
   correlated receipt and bounded checkpoints.
5. Check the active origin, tenant and company after each application
   navigation and before each application action. Allow manual authentication
   on the enrolled sign-in flow and resume application actions only after the
   approved context is verified. The hosted finalizer compares the observed
   currency and totals to the issued fixture, and uses a fresh company-scoped
   read to confirm the same draft is unique, open and unposted before publishing.
   The worker accepts only the enrolled fixture, browser flow and destinations. The approved LedgerLinc run cannot edit authentication,
   company setup or FarHeap resources.

## Rollout

Publish the canonical clearing contract and advance the xFactory consumer pin.
Wire the private enrollment and Portfolio action with dispatch disabled, then
exercise refusal, replay, timeout and receipt validation without a fixture.
Verify the signed-in CPC browser checkpoint before the isolated fixture issuer
is enabled for the single approved run. Remove the browser binding to disable
new scheduling. Resolve in-flight runs by their existing reference.
