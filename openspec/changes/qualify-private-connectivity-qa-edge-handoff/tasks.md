## 1. Source evidence and exact protected registration

- [ ] 1.1 Independently qualify the exact current receipt and approved immutable reachability, preserve original evidence history, and verify the selected source and public disclosure scope.
- [x] 1.2 Register solely the reviewed receipt in the existing Feature 043 verifier register. Verify exact-reference and revocation refusals. Preserve all prior records, definitions and validation policy.
- [x] 1.3 Review the exact change with the existing T007/T010 owners. Run the existing validation and independently authenticate the required exact-head E output. Replay retained default T010, T017 and T023 from their own trusted input roots.

Step 1.2 evidence: [PR #1366](https://github.com/opensoft/openXfactory/pull/1366) registered the reviewed receipt at exact head 1f782b00 and landed on 2026-11-23 as 5a861217. It added one register entry and the matching test assertions. The earlier entries, the active definition and the verification rules did not change. On 2026-12-29 the verifier on `main` accepted the exact receipt and refused a wrong commit, path, digest and subject, and a revoked grant.

Step 1.3 evidence: Brett Heap's [authentication record](https://github.com/opensoft/openXfactory/pull/1366#issuecomment-7110517789) of 2026-11-23 covers exact head 1f782b00, its CI and review, and passing retained T010, T017 and T023 default replays. The authenticated source manifest SHA-256 is 6a4cab204960097bb5f337e293a201cf2469df96fd31f7520403e40b6fdc22b5. The replays used private inputs and were not repeated for this entry.

## 2. Separate definition activation

- [ ] 2.1 Prepare the independently reviewed successor freeze and explicit historical-reader transition only under its separate E source scope. Keep all 68 task rows and actual gate sequences intact.
- [ ] 2.2 Activate only after actual protected readback and default verification select the approved definition. Do not reconcile Tenant or advance Q1 through this source-only proposal.
