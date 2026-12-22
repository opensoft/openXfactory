# Design decisions for feature 050

Status: draft
Kind: implementation research

These decisions describe how to implement the approved behavior. They confer no release or domain authority.

| Question | Selected approach and rationale | Alternative considered |
| --- | --- | --- |
| How should a pilot on an older release load the fifth check? | Keep a reviewed declaration outside `stack.yaml`. The existing [domain pin validator](../../scripts/validate-domain-openxfactory-pins.py) resolves upstream paths at the released ref. Obtain a distinct approved commit and manifest digest before reading or running pilot components. | Patching the released checkout would erase the old-pin control. A floating branch cannot establish tested bytes. |
| What can be shared? | Publish ordered predicates, outcomes and test inputs as portable data. Node and Python independently validate and evaluate the same tables. Compare both to reviewed expected transitions, then vary schedules using a recorded seed. | Generating one interpreter from the other could reproduce a single decision defect on both sides. A shared SDK is deferred. |
| How should authority be tested? | Derive the case set from a reviewed caller inventory, shipped requests, routes and the contract. Let the driver obtain its own scoped identity and compare decisions to controlled grants. Domain mappings preserve existing codes as in [MCP conformance](../../scripts/validate-factory-mcp.py). | A self-reported list of supported actions would omit unmapped paths. Static inspection cannot prove revocation at use. |
| How can a neutral driver observe effects? | The domain harness starts an isolated target. Supply the upstream provider double over a test-only channel and let the driver control its barriers and counters. Independent readback uses only the published surface. | A deployed upstream listener violates the [constitution](../../.specify/memory/constitution.md). Replayed observation files cannot establish which run produced a receipt. |
| What permits a resend? | Compare the provider's guarantee to all outstanding attempts on the original identity. Fence and observe non-acceptance in that order when durable deduplication is absent. Require independent restore bounds. | A lease protects local commits. It cannot retract an effect accepted by the provider before takeover. |
| How is success counted? | Use the [scenario map](../../tests/avatar_runtime/conformance/scenario-test-map.yaml) and [execution validation](../../scripts/hermes_runtime_validation/pytest_execution_validation.py) patterns. Check exact identities, phase outcomes and assertions. Separate seeded control rejection from a failed test harness. | A count alone permits an extra passing case to hide an omitted refusal. |
| Where does the profile live before release? | Keep a new package under `scripts/headless_profile/` and templates outside the contract tree. The [coverage inventory](../../scripts/validate-sonar-coverage.py) classifies Python by source root. The [release collector](../../scripts/hermes_runtime_validation/release.py) already includes entire subtrees. Assert exclusion before provisional landing. | Placing provisional code under the Hermes validator could include it in an unrelated cut. |
| How does publication work? | Use the [versioning policy](../../docs/contract-versioning-policy.md) and [release verifier](../../scripts/validate-contract-release.py). Register selected members explicitly in a version-aware inventory after pilots report. Bind a realized commit externally after merge. | A self-referential commit field cannot prove the tree containing it. A manifest entry alone may leave a component out of the closed release inventory. |

The [pilot evidence pattern](../040-private-connectivity/contracts/pilot-evidence.md)
separates observed results from decisions. For this feature a fixture report exercises the
same reader as a real submission and carries its own evidence class. Neither a run seed
nor a synthetic approval becomes operating authority.
