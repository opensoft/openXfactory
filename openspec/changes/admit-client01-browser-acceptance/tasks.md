## 1. Canonical registration

- [x] 1.1 Record the authorized pilot scope and validate this OpenSpec change.
- [ ] 1.2 Add the operation and bounded receipt schema, and test registry closure, invalid receipt rejection and backwards compatibility with preflight.
- [ ] 1.3 Land the required checks and review. Publish the accepted contract release and verify its inventory and tag.

## 2. Private consumer and worker

- [ ] 2.1 Advance the xFactory canonical pin and add the operation to the existing clearing workflow. Test exact caller, approval, digest, CPC and QA binding checks, including replays.
- [ ] 2.2 Bind the interactive browser handler on the existing OmniWorker. Verify the fixed operation, manual sign-in checkpoint, company guard and fail-closed browser transitions with no fixture.
- [ ] 2.3 Wire the Portfolio action to the isolated fixture issuer and evidence finalizer. Test restart and ambiguous response handling with one issuance and one acceptance at most.

## 3. Live acceptance

- [ ] 3.1 Dispatch from the signed-in Portfolio on Eagle with Windows App closed and verify the request lands on the intended CPC.
- [ ] 3.2 Complete any manual sign-in prompt, stage one synthetic invoice for Client 01 and run the browser acceptance. Verify one open unposted draft with the reference and exact totals, and verify the linked PDF hash matches.
