## ADDED Requirements

### Requirement: Pinned headless profile and adoption gate

openXfactory SHALL supply a canonical headless architecture check invoked from the verified
source selected for the profile against an explicit target and its declaration. The check MUST
cover the published interface, component isolation, execution behavior, supported upgrades and
legacy obligations. The check SHALL act as the independent client. It issues requests only
through the published API under identities obtained through the domain’s declared enrollment
path, injects the fault schedule itself, uses per-run unpredictable values that must reappear
in effects and evidence, and counts effects at an upstream-supplied provider double.
Domain-reported observations alone MUST NOT satisfy a required case. The driver SHALL require
a positive control and a separate seeded-defect run that detects the injected fault. An
unexpected pass invalidates the run. An adopting domain MUST fail its gate on a missing
declaration, omitted required case, unverified result or nonzero check. An older contract pin
alone MUST retain its previous obligations and MUST NOT establish headless conformance.

Only the domain owner MAY request a migration hold. The release gate MUST verify attributable
evidence of that request and Brett Heap’s approval for the named domain, scope, reason and
exit condition. The record MUST name the approver, last review and next review date. The gate
MUST require renewed review within 90 days of approval or last review and specifically for
every proposed required edition. It MUST reject stale, self-approved, incomplete or unverified
holds. A hold retains prior obligations and MUST NOT count as adoption.

Before a required edition, at least one full minor release SHALL warn every domain that has
not declared the profile. The fault schedule SHALL run only against an isolated target in the
domain’s own execution lane that is torn down with the job. A check against a registered
managed subject SHALL be read-only unless the managing factory executes it under an accepted
request.

Before bundling, a pilot declaration MUST keep the existing contract release commit and tag
unchanged and independently identify a reviewed upstream profile commit and a manifest of file
digests for the checker, profile, tables, interpreter sources, validator, vectors and driver
including the provider double. The domain gate MUST verify the commit and all digests before
execution. Missing, mismatched, withdrawn or locally substituted components MUST block
conformance. A declaration MUST NOT be silently dropped on verification failure.

After all three pilots report, the additive minor release MUST require a reviewed disposition
of each report, both interpreter results, conformance evidence for the final digest, an
inventory, compatibility statement, changelog, realized commit, file digests and verified
annotated tag. Affected pilots MUST repeat their evidence after any behavioral change. A
domain adopting that release MUST verify the bundled checker, retire the pilot override and
rerun the pack. Mandatory enforcement and starter activation require a later, separately
ratified breaking release.

#### Scenario: An existing domain opts into the additive profile

- **WHEN** its reviewed declaration selects the headless profile and the selected verified checkout supplies the check
- **THEN** the domain gate runs that check in addition to the existing checks
- **AND** a local copy or a skipped required behavior case cannot satisfy the gate

#### Scenario: A required edition becomes the new domain baseline

- **WHEN** the required edition has been released through the breaking-change process and a new domain is generated
- **THEN** the starter supplies the profile, ownership declarations, fixture templates and pinned check by default
- **AND** deleting or disabling the profile fails validation on that edition, and a second starter run preserves local overlays

#### Scenario: An existing factory cannot yet upgrade

- **WHEN** a domain retains a previous pin pending migration
- **THEN** the family inventory shows the domain owner, outstanding obligations and a migration hold naming its approver, reason, review date and exit condition
- **AND** the previous release's green checks cannot satisfy the required edition

#### Scenario: Observations are replayed instead of executed

- **WHEN** a target returns recorded observations, or the run's unpredictable values do not reappear in effects and evidence
- **THEN** the check fails the affected cases and conformance is withheld

#### Scenario: The seeded defect goes undetected

- **WHEN** the check enables its seeded double-effect defect and the run still passes
- **THEN** the run is reported invalid and cannot satisfy the gate

#### Scenario: A required edition is proposed before the pilots report

- **WHEN** a required edition is proposed without recorded outcomes for all three pilots, without a preceding full minor release of warnings, or with a hold lacking required fields, authorized approval or current review
- **THEN** the release gate refuses the edition

#### Scenario: A fault run is pointed at a managed surface

- **WHEN** the check is asked to inject faults into a target that resolves to a registered managed subject
- **THEN** the check refuses to run its fault schedule there
- **AND** read-only readback against that target is labelled hosted or managed evidence

#### Scenario: A pilot has an older released contract

- **WHEN** the same old release is exercised without a declaration and then with an approved provisional declaration
- **THEN** only the declaring run adds the separately pinned fifth check and both runs retain the four release checks
- **AND** a missing pilot checkout or one mismatched digest fails the declaring run before execution

#### Scenario: The profile joins an additive minor while enforcement is deferred

- **WHEN** all three reports and final release evidence are verified but mandatory adoption has no separate ratification
- **THEN** an upgrading adopter verifies all five checks from its tagged checkout and rejects any lingering pilot override
- **AND** non-adopters retain their original obligations and a changed final digest cannot reuse stale pilot evidence

#### Scenario: A hold is populated but lacks valid authorization or timely review

- **WHEN** the gate tests an approval by the wrong person, a review older than 90 days and a missing review for a newly proposed edition separately
- **THEN** each case blocks advancement despite all four descriptive fields being present
- **AND** a current hold requested by the owner and approved by the designated approver remains visible without claiming adoption

### Requirement: Evidence is scoped to the tested surface

A conformance result SHALL name the domain, profile, tested revisions and component
combinations, covered callers and scenarios, assertion counts, negative controls, unresolved
gaps and reversal outcome. The result MUST distinguish offline, CI, hosted and managed
deployment evidence. Reports MUST exclude raw sensitive records, credentials and provider
payloads. A fixture pass MUST NOT establish a hosted rollout or confer permission to retire a
route.

The adoption record MUST identify the approved evidence scope, applicable cases, authorizing
owner and required environments. Only an explicitly approved fixture-only scope MAY satisfy
the required edition using synthetic evidence alone. The verdict MUST be labelled fixture-only
and limited to that scope. A domain MUST NOT omit operational, hosted or managed evidence
required for its scope or use a fixture verdict to authorize a deployment or real-data use.

#### Scenario: A passing local run has no hosted confirmation

- **WHEN** a domain provides only synthetic success and refusal cases
- **THEN** the result records the covered offline behavior and leaves hosted and deployment status unverified

#### Scenario: A known caller has no applicable evidence

- **WHEN** the input inventory includes an unmapped consumer or an empty check for a declared operation
- **THEN** the verifier reports that gap and withholds conformance for the affected scope

#### Scenario: A domain adopts on synthetic fixtures only

- **WHEN** a domain has an explicitly approved fixture-only scope and passes every applicable synthetic case without a hosted run
- **THEN** the result satisfies only that scope of the required edition and is labelled fixture-only
- **AND** hosted, managed and real-data status are shown as unverified

#### Scenario: A synthetic result cannot replace required operating evidence

- **WHEN** the approved scope requires a hosted run or operational recovery proof and only synthetic results exist
- **THEN** the gate withholds conformance for that scope and names the missing evidence
- **AND** neither a fixture label nor another pilot’s approval can waive it

## MODIFIED Requirements

### Requirement: The conformance-check pack is openxFactory-owned and runs from the pinned checkout
The neutral domain-repo conformance-check pack — `scripts/check-inventory-consistency.py` (inventory consistency), `scripts/check-workflow-state-parity.py` (workflow state parity), `scripts/check-openxfactory-pin.py` (openxFactory pin ancestry), and `scripts/validate-client-identity-roster.py` (client identity roster conformance) — SHALL be owned by openxFactory and run from the pinned openxFactory checkout against a target domain repository, never copied into domain repos.
Each check takes its target (the domain repo root, or its `workflows/`
directory) as an explicit argument, the same consumption shape as the
existing canonical validators. Pack membership is what confers BLOCKING
status: the roster check joins the pack because a nonzero exit from any
member fails the domain gate, and no other promoted mechanism makes a
canonical validator blocking.

A declaring domain SHALL add the canonical headless architecture check as a fifth blocking member. Its harness SHALL launch an isolated running target for this check. During provisional adoption, the four existing checks MUST run from the released contract checkout. The fifth MUST run from a separately verified pilot checkout at the approved commit with the declared file digests. After a domain upgrades to the bundled profile, all five MUST run from its single verified release checkout. On an edition allowing opt-in, a domain without a declaration SHALL run the four existing members unchanged and MUST NOT claim headless conformance.

#### Scenario: A domain repo invokes the pack from its pinned checkout

- **WHEN** a DomainxFactory validate chain resolves its pinned openxFactory checkout (via `OPENXFACTORY_ROOT` or the aggregation sibling path)
- **THEN** the four checks are invocable from that checkout against the domain repository, each handed the target repo (or its workflows directory) as an argument
- **AND** a nonzero exit from any check fails the domain gate

#### Scenario: A copied check is a conformance defect

- **WHEN** a copy of one of these check scripts is found inside a domain repository
- **THEN** it is a conformance defect of this capability, and the domain gate MUST be repointed at the pinned-checkout copy

#### Scenario: The pin-check overlap is a declared non-goal

- **WHEN** `check-openxfactory-pin.py` and `validate-domain-openxfactory-pins.py` coexist on the openxFactory scripts surface
- **THEN** both remain valid entry points — the pin checker classifies aggregation-pointer ancestry, the canonical validator checks the declared pin block — and merging them is deliberately deferred to its own change (design D3), not a defect of this capability

#### Scenario: A roster nonconformance fails the gate rather than reporting

- **WHEN** `validate-client-identity-roster.py` finds an intra-repo entry nonconformance in the target repo's roster fragments
- **THEN** it exits nonzero and the domain gate fails
- **AND** the cross-domain composition concerns are NOT reported here — they are the doc-health family's, which leaves the gate exit unchanged

#### Scenario: A declaring domain's pack includes the headless check

- **WHEN** a domain whose reviewed declaration selects the headless profile runs its gate
- **THEN** the headless check runs as a pack member from the verified profile checkout and a nonzero exit fails the gate
- **AND** a domain without the declaration on an opt-in edition runs the four existing members only
