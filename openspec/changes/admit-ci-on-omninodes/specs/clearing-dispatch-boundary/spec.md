## MODIFIED Requirements

### Requirement: The clearing repository is the single door to a governed execution host
Exactly ONE repository — the CLEARING REPOSITORY — SHALL be authorized to
originate execution on a governed execution host, and no other repository
SHALL be broadly authorized to do so. The provider-side runner group serving
that host restricts BOTH the repositories that may reach it AND the exact
workflow paths permitted, and the workflow allowlist CONVERGES to exactly
ONE PERMANENT ENTRY per group: the clearing workflow's exact path, admitted
by the operator once.

A host-touching job SHALL BE DECLARED IN THE ARTIFACT THE PROVIDER
EVALUATES ITS WORKFLOW ALLOWLIST AGAINST — that is the provider-neutral
property, and it is what makes the allowlist entry and the job the same
subject. Delegating a host job to an artifact the provider does not evaluate
is non-conformant, because the delegated artifact would need an allowlist
entry of its own and the door would no longer be single. On the estate's
current provider that evaluated artifact is the workflow file DIRECTLY
CONTAINING the job requesting the runner, so the realization is that every
host-touching job lives physically inside the clearing workflow file and a
host job delegated to a reusable or called workflow is refused (design D2
records the provider-specific evidence for that resolution).

Existing host-touching workflows that predate this contract SHALL be carried
as a CLOSED, ENUMERATED GRANDFATHER LIST which is APPEND-NEVER and
SHRINK-ONLY: no workflow is ever added to it, each member retires into a
clearing operation, and the enumeration reaching empty is what convergence
means. The enumeration SHALL be machine-readable data that the
authoring-time guard and the periodic attestation BOTH READ — one list, not
a copy per consumer — and each member SHALL declare its workflow
identifier, THE GOVERNED RUNNER GROUP it targets, the governed-host job
identifiers it declares, and whether that member currently HOLDS AN
ALLOWLIST ENTRY on that group. The group attribution is required because the
expected allowlist of one group cannot be computed from a list that does not
say which group a member belongs to; the allowlist-entry status is required
because a member with no entry is already fail-closed and must not be
reported as the same condition as an entry nobody granted. Enforcement is FAIL-CLOSED and the failure mode is stated rather than
assumed: a job requesting a governed host from outside the permitted set is
not executed ungoverned, it is never claimable. Any future reconsideration of
direct access SHALL be a SINGLE EXACT WORKFLOW PATH on a protected default
branch; repository-wide admission is refused.

CONVERGENCE IS A TERMINAL STATE, NOT AN ENTRY CONDITION, and the difference
SHALL be stated where it is measured. Between this contract's ratification
and the operator act that admits the clearing workflow's path to each group,
the allowlist does NOT contain that path — so the convergence scenario below
reads FALSE in that interval by construction. That interval is a NOT-YET-
CONVERGED state and SHALL NOT be reported as a single-door breach; only an
allowlist entry that the expected set does not derive is a breach.

**An omniNode is not a governed execution host.** The `omninode-ci-admission` requirement "An
omniNode is not a governed execution host" defines one. This requirement and the rest of this
capability SHALL NOT apply to an omniNode, and CI SHALL reach one only as that capability says. A
machine SHALL NOT be both. No governed runner group SHALL hold a runner of an omniNode, and
nothing here admits CI, or any other new route, to a governed execution host.

**Modified over `add-clearing-dispatch-boundary`'s addition by admit-ci-on-omninodes (2026-12-29):** — that ratified change adds this requirement and has not been archived. This block keeps all of its text and adds what an omniNode is.

#### Scenario: A factory dispatches a governed-host job directly
- **WHEN** a workflow in a repository other than the clearing repository requests a governed runner group
- **THEN** the job MUST NOT execute
- **AND** it remains unclaimable rather than being served by a runner
- **AND** the attempt is observable as a queued job that no runner can claim

#### Scenario: The allowlist is measured at convergence
- **WHEN** the workflow allowlist of a governed runner group is read from the provider
- **THEN** it MUST contain the clearing workflow's exact path
- **AND** every other entry MUST be a current member of the enumerated grandfather list

#### Scenario: A host job is moved into a reusable workflow
- **WHEN** a change moves a job that requests a governed runner group out of the clearing workflow file into a reusable or called workflow
- **THEN** the change MUST be refused as non-conformant
- **AND** the reason recorded is that the allowlist is evaluated against the file containing the job

#### Scenario: Someone proposes adding a workflow to the grandfather list
- **WHEN** a change proposes adding a workflow path to the enumerated grandfather list
- **THEN** it MUST be refused
- **AND** the host-touching lane it wanted MUST instead be expressed as a permitted operation of the clearing workflow

#### Scenario: Direct access is reconsidered later
- **WHEN** an operator ruling admits a producing repository's own path to a governed runner group
- **THEN** the admission MUST name a single exact workflow path on a protected default branch
- **AND** a repository-wide or pattern admission MUST be refused

#### Scenario: An omniNode's runner is found in a governed runner group
- **WHEN** the runners of a governed runner group are read from the provider and one belongs to a machine recorded as an omniNode
- **THEN** it MUST be reported as a breach of the single door
- **AND** the machine MUST take no work by either route until it is recorded as one or the other
