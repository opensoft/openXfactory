## 1. Source evidence and exact protected registration

- [x] 1.1 Independently qualify the exact current receipt and approved immutable reachability, preserve original evidence history, and verify the selected source and public disclosure scope.
- [x] 1.2 Register solely the reviewed receipt in the existing Feature 043 verifier register. Verify exact-reference and revocation refusals. Preserve all prior records, definitions and validation policy.
- [x] 1.3 Review the exact change with the existing T007/T010 owners. Run the existing validation and independently authenticate the required exact-head E output. Replay retained default T010, T017 and T023 from their own trusted input roots.

Step 1.1 evidence: [PR #1364](https://github.com/opensoft/openXfactory/pull/1364) landed the receipt on 2026-11-23 as 51503c98 after nine independent specialist reviews of its exact head. On 2026-12-29 the receipt on `main` still had SHA-256 b1dc1572219fac0b2567a23c18c871d1468a1d553428890c57d009e94f0b8d63, and all six files it cites matched their digests, were reachable from `main` and were unchanged there. The decision's twelve source paths and Tenant base commit match the reviewed scope file.

Original history: the first local receipt commit, 5fe61d54, was made in a temporary folder and was not found on the development machine on 2026-12-29. Its receipt is still reproducible. Replacing the landed materials commit 01006b2d332110e7cc836151566f0788277d7fdd in the published receipt with the original local one, b82478cc1b280afaafbecf451f3226d05cf0c462, gives the original SHA-256 recorded in design.md.

Public disclosure: on 2026-12-29 Claude Code read the receipt, its review files, this packet and the cited grant, and scanned the commits that published them. It found no secrets, credentials, IP addresses, cloud account identifiers or real customer data. The main new public detail is the twelve Opensoft-Tenant file paths with one-line effects and no file contents. Brett Heap received these findings and approved ticking this step the same day.

Step 1.2 evidence: [PR #1366](https://github.com/opensoft/openXfactory/pull/1366) registered the reviewed receipt at exact head 1f782b00 and landed on 2026-11-23 as 5a861217. It added one register entry and the matching test assertions. The earlier entries, the active definition and the verification rules did not change. On 2026-12-29 the verifier on `main` accepted the exact receipt and refused a wrong commit, path, digest and subject, and a revoked grant.

Step 1.3 evidence: Brett Heap's [authentication record](https://github.com/opensoft/openXfactory/pull/1366#issuecomment-7110517789) of 2026-11-23 covers exact head 1f782b00, its CI and review, and passing retained T010, T017 and T023 default replays. The authenticated source manifest SHA-256 is 6a4cab204960097bb5f337e293a201cf2469df96fd31f7520403e40b6fdc22b5. The replays used private inputs and were not repeated for this entry.

## 2. Separate definition activation

- [ ] 2.1 Prepare the independently reviewed successor freeze and explicit historical-reader transition only under its separate E source scope. Keep all 68 task rows and actual gate sequences intact.
- [ ] 2.2 Activate only after actual protected readback and default verification select the approved definition. Do not reconcile Tenant or advance Q1 through this source-only proposal.
