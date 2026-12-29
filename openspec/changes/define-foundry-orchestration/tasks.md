## 1. Review the proposal

- [ ] 1.1 Review the [requirements](specs/foundry-orchestration/spec.md) against the [design](design.md). Record a disposition for every scenario, including failed authorization, duplicate delivery and withdrawal after launch.
- [ ] 1.2 Confirm the division of work with the domain, omniGate, enrollment, Hermes, clearing and worker owners. Record remaining conflicts and block incompatible changes.
- [ ] 1.3 Confirm that the [settled questions](design.md#settled-questions) cover what the build needs. Leave none to be settled during implementation.
- [ ] 1.4 Record the state of each [dependency](design.md#dependencies-on-other-decisions) as accepted, changed or refused. Verify that this change still holds for any that were refused. Treat the worker draft as decided together with this one.
- [x] 1.5 When a PR exists, generate its sequencing ledger row with the real PR number, inspect the diff and require `scripts/validate-sequenced-after.py . --ledger-diff` to pass. Verify strict validation with the pinned CLI on that revision.
- [ ] 1.6 Record the owner's decision on that exact revision. After ratification, link one openXfactory Spec Kit feature and map every scenario to its implementation and evidence.
- [ ] 1.7 Review this draft together with the [worker draft](../define-worker-identity-and-learning/proposal.md). Verify that the two match. The owner decides both together, on one revision.
- [ ] 1.8 Have the Foundry owner approve the escape tests for the [isolation levels](design.md#match-the-isolation-to-the-risk) that openXfoundry writes. The owner approved the level 1 tests on December 28, 2026. Levels 2 and 3 remain, and so does the digest of the finished level 1 programs. The rules for each level and the 30-day limit are settled.
- [ ] 1.9 Agree the [Rings exception](../add-temporary-host-record/specs/omnigate-rings/spec.md) with the Rings owner. Verify that stage 3 stays closed until it is ratified or the workstation holds a lease that covers its ring.
- [ ] 1.10 Agree with the xFactory-Installer owner who delivers the signed installer and when. Verify that stage 3 stays closed until its signature has been checked on the workstation.
- [ ] 1.11 Confirm that codeXfactory has a private ring, a credential broker that can issue the job's grant and a service for [Atlas's worker record](../define-worker-identity-and-learning/design.md#where-the-worker-record-lives). Record what is missing.
- [x] 1.12 Decide which requirements move to openXfoundry's own specification under the [component layout](../split-factory-components/design.md). The owner decided this on December 28, 2026. See the [settled questions](design.md#settled-questions).
- [ ] 1.13 Review this draft together with [openXfoundry's draft](https://github.com/opensoft/openXfoundry-spec/pull/2). Verify that each rule has one home, that the two agree and that no runtime is selected before both are ratified.

## 2. Specify the offline contracts

- [ ] 2.1 Define the caller operations in [the API tables](design.md#6-separate-what-callers-see-from-what-operators-see) as versioned schemas and an OpenAPI description. Verify that no caller example contains a node, worker, launcher, runtime or native task name.
- [ ] 2.2 Define the permit, with the attempt number, work order digest, recovery number and [one ring per attempt](design.md#rings-apply-from-the-first-job). Verify that existing Rings examples still validate unchanged and that a missing, second or unselected ring is refused.
- [ ] 2.3 Define the [launcher contract](design.md#4-keep-the-launcher-contract-small). Verify that incompatible versions, missing guarantees, expired bindings and governed host classes are refused before launch.
- [ ] 2.4 Specify when an attempt opens, is held and closes, with the offline limits. Verify each against the headless recovery table. Demonstrate that a job cannot have two open attempts.
- [ ] 2.5 Map the applicable clearing, consent, ring and evidence checks to admission, redemption and acceptance. Verify that register membership, job schemas, pins and released documents remain unchanged.
- [ ] 2.6 Define the [execution classes](design.md#8-give-privileged-work-a-disposable-sandbox). Verify that a runtime cannot raise its class.
- [ ] 2.7 Define the [node maintenance](design.md#9-treat-node-maintenance-as-a-separate-rare-job-type) proposal, Foremen review, owner approval and two-hour window. Verify that a missing review, a longer window, a changed digest, a personal device or an unregistered governed operation is refused.
- [ ] 2.8 Define [agent and model choices](design.md#choose-the-agent-and-model-for-a-job), key references and spending caps. Verify that unapproved choices, embedded keys, service keys and disallowed providers are refused before placement, and that one cap covers every attempt of a job. Put these choices and the ring in fields that the approval covers. Bind one runtime capability grant to the permit.
- [ ] 2.9 Define the host proof, the clearing admission record and the temporary host record as interfaces this design needs from their owners. Include the worker that the temporary record names. Agree the [lease exception](../add-temporary-host-record/specs/worker-enrollment-broker/spec.md) with the enrollment owner. Verify that a temporary record cannot be used as a lease or to register a runner.
- [ ] 2.10 Define the [isolation rules](design.md#match-the-isolation-to-the-risk) and the Foremen's answers. Verify that the highest answer applies, that an unsure or missing answer goes to the owner and that no agent, runtime or launcher can lower a level. Define the approved package list, with exact versions and digests, and who may add to it.
- [ ] 2.11 Define the [lookup during a job](design.md#look-up-protected-records-during-a-job): its scope in the work order, the request at the action gate, the bounded packet and the record. Verify that the Memory Gateway schemas stay unchanged and that a profile needing the route is refused until it is qualified.
- [ ] 2.12 Define the [test attempt](design.md#test-attempts-come-before-evidence): its approval, the evidence it may skip and what may be done with its output. Verify that real inputs are refused and that nothing qualifies by itself.
- [ ] 2.13 Define how the three Foremen layers settle a held job that only agents approved. Verify that a disagreement goes to the Foundry owner and that the agent that did the work is refused.
- [ ] 2.14 Define the separate records for a verified, recorded and approved result. Verify that a governed host's result counts only after clearing's hosted check.

## 3. Test the shared rules offline

- [ ] 3.1 Build a deterministic harness with a fixed clock, a synthetic client, a fake host, two independent fake launchers, two independent fake runtimes and a separate counter for starts and input releases. Verify it needs no production identity, device, network or live queue. Publish it so that openXfoundry can use it without including this repository.
- [ ] 3.2 Run the [acceptance tests](design.md#acceptance-tests). Record expected and actual outcomes, refusal reasons and counts. Fail on any unauthorized start, input release or disclosure.
- [ ] 3.3 Test permit replay, expiry, wrong host and withdrawal between launch and redemption. Require zero input releases and zero starts in every case. Lose the reply to a redemption and require one start at most.
- [ ] 3.4 Run headless, enrollment, ring, workflow, Omnigent overlay and clearing regression suites. Link exact inputs, revisions and results in the traceability record and label missing evidence as blocked.
- [ ] 3.5 Request an unapproved agent, a refused provider, an embedded key and a service key. Require a refusal before placement in each case.
- [ ] 3.6 Exercise [communication and execution](design.md#communication-and-execution) separately and together with synthetic room and session events. Verify zero starts on message replay, independent worker checks when chat is unavailable and no evidence disclosure from a shared link.
- [ ] 3.7 Cut off a host, let a laptop sleep past its offline limit and leave a held job unanswered. Require work to stop on time and no automatic release, closure or retry.
- [ ] 3.8 Test the [temporary host record](design.md#the-temporary-host-record) after expiry, after withdrawal, on a second host and while another automated job runs. Require zero starts, zero input releases and no use as a lease.
- [ ] 3.9 Simulate jobs that fit a rule, fit none and lack a fact. Return three Foremen answers, two answers and one unsure answer. Swap an approved package for another version. Offer only a weaker node, then let its evidence pass 30 days. Require the highest level, a wait for the owner, level 3 for the swapped package and zero starts on a weaker node. Offer a node that has passed only a higher level, a job that needs an untested network and an agent job with protected data. Require a tested level, a wait and two virtual machines.
- [ ] 3.10 Simulate lookups inside and outside the scope, past the limit, after consent is withdrawn and with the gateway down. Require zero records outside the scope, zero content in the logs and no change to the job.
- [ ] 3.11 Run test attempts for an untested configuration, node, ring and launcher. Require one skipped check in each, a refusal for real inputs and no qualification without acceptance. For an escape test, require the approved digest in place of skill evidence and a refusal when the programs or openings differ.
- [ ] 3.12 Cut contact during agent work and hold a job that only agents approved. Require model calls that stop on time and a Foremen decision.

## 4. Hand off without enabling live work

- [ ] 4.1 Mark every contract `candidate` until two real implementations use it. Publish a compatibility matrix for the candidate and its consumers. Verify historical examples still validate and distinguish offline conformance from a released contract.
- [ ] 4.2 Document the [migration order](design.md#migration-plan) with owners, entry conditions, audit checks and rollback. Verify that every runtime, deployment and retirement decision has a separate owner and evidence requirement.
- [ ] 4.3 Check that every scenario has a disposition and review coverage before promotion. Confirm that no implementation task in this change installs a launcher or runtime, enrolls a worker, authorizes a new operation, grants administrator rights or routes live work.
