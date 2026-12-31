## Purpose

Preserve each omniWorker's identity, qualified skills and history
across tool changes. Require behavioral evidence for each agent configuration.
The `foundry-orchestration` capability holds the rules for attempts, permits
and work orders.

In these rules the **owner** is the person accountable for the owning factory. The owner of
a machine has no part in them. An **xMan** is one agent on a team of xMind, and two or more
are **xMen**. A **Forman** is the xMan that leads a team, and two or more are **Formen**.
These rules call on three of them, the Domain, Tenant and Subject Formen.

A **worker copy** is one installed copy of a worker on one node. It has the worker's ID and
its own copy number. A signed copy of the worker record is a document and not a worker copy.
An **installation** and a **job for a team** mean what the `foundry-orchestration` capability
says.

## ADDED Requirements

### Requirement: Persistent worker identity and qualified skills

The owning factory SHALL identify each omniWorker by a stable, never reused
ID within its scope. It SHALL retain the worker's history independently of
display name, current host, tools, profession, wallet or running process.
Each skill qualification SHALL name the skill, domain authority, profile
revision, exact configuration or command, scope, evidence, validity and
withdrawal state. Workers using that exact combination SHALL be able to rely
on the same qualification. The factory SHALL separately approve each worker
to use it and SHALL be able to withdraw that approval for one worker. An
approval and its withdrawal SHALL apply to every copy of that worker.
omniGate SHALL require a current qualification and a current worker approval
for every requested skill. The only exception is the `foundry-orchestration` requirement
"Test attempts produce evidence". A job SHALL name a skill through the envelope's
existing capability field. A worker SHALL NOT qualify a configuration it uses
or approve itself.

A new owner, or a copy set up to live separately, SHALL receive a new worker
ID with a record of its origin. A change of profession SHALL keep the ID, end
approvals for the earlier work and require approval for the new work. The
factory SHALL keep performance history by profession.

The record of a worker in a team SHALL name its installation, team and role, and its
subject when it has one. A job for a team SHALL go only to a worker whose record matches
all of them, as the `foundry-orchestration` rules say.

The factory ID SHALL suffice to identify the worker for assignment and
history lookup. All job and evidence permissions SHALL still apply.
omniGate SHALL refuse a profile that requires an outside identity or
authority check it does not support.

#### Scenario: A worker claims an unverified skill

- **WHEN** an available worker advertises a skill but the evidence is missing, withdrawn, expired or for another configuration
- **THEN** omniGate refuses every choice of that worker for the job and releases no inputs

#### Scenario: Two workers use one tested configuration

- **WHEN** Atlas and a colleague use the identical qualified configuration and the factory has approved only Atlas
- **THEN** the configuration needs no second test, Atlas is eligible and the colleague stays ineligible until the factory approves that worker

#### Scenario: Atlas changes profession

- **WHEN** the factory moves Atlas from software testing to billing
- **THEN** he keeps `W-127` and his history, his testing approvals end and his testing record is not presented as billing experience

#### Scenario: A tool change is offered as independent review

- **WHEN** a job requires a different reviewer and its author is presented under a new tool or display name
- **THEN** the factory recognizes the same worker ID and refuses that reviewer

#### Scenario: A profile requires an unsupported outside check

- **WHEN** a worker profile requires a wallet proof or an outside ID check and omniGate supports no such check
- **THEN** omniGate refuses the profile before reserving capacity and does not fall back to a weaker one

### Requirement: Guilds and crews

The factory MAY group workers in two ways. A **guild** SHALL be a group of workers with
the same or similar skills. A **crew** SHALL be a group of workers brought together for
one approved procedure, and its members MAY come from different guilds. A crew's record
SHALL name that procedure, its version and the role of each member. A worker MAY belong
to several guilds and crews.

Membership SHALL NOT grant a permission, qualification, worker approval, memory or job.
Each member's part in a crew SHALL be a separate job with its own attempt and permit.
Membership SHALL NOT count for or against independence, which the review rules decide.

#### Scenario: A worker joins a guild

- **WHEN** Atlas joins the security guild without an approval for a configuration that its members use
- **THEN** he stays ineligible for that work until the factory approves him to use it

#### Scenario: A crew works from several guilds

- **WHEN** a release crew has members from the coding, security and testing guilds
- **THEN** each member works under its own job and permit, and no member receives another's inputs or approvals through the crew

### Requirement: Independent review matched to risk

The job's policy SHALL set a review level before work starts. The Domain, Tenant and Subject
Formen SHALL apply that policy, name the reviewer and record the decision. The author SHALL
NOT choose the reviewer, or choose or lower the level. An omniWorker SHALL do the review
where one qualifies. At every level the reviewer SHALL be a different worker, SHALL NOT have
contributed to the work and SHALL receive the result and its evidence without the author's
private notes. Copies of one worker share its ID, so no copy SHALL review the work of
another. Neither worker SHALL have been set up as a copy of the other, even when each has its
own worker ID.

- **Routine** work SHALL accept any other worker qualified to review it.
- **Important** work, including security, production and procedures shared
  across workers, SHALL also require a reviewer using a different model. With the reviewer,
  the Formen SHALL name the models that it may use. None of them SHALL be a model that
  produced the work, as the records of its attempts show. The approved work order of the
  review job SHALL list only agent configurations with those models.
- **Highest risk** work, including changes to permissions or safety rules,
  SHALL require a decision by the owner. An agent review is advice.

When no other qualified worker exists, the Domain Forman SHALL review routine work itself.
If it helped with that work, the owner SHALL review it. Important work SHALL wait for a
qualified worker. Until the three Formen are in service, the owner SHALL do their part in
this requirement.

#### Scenario: A close colleague reviews important work

- **WHEN** Atlas changes a security check and the proposed reviewer is another worker using the same model
- **THEN** that review does not satisfy the important level even though the worker IDs differ

#### Scenario: The reviewer's node offers the author's model

- **WHEN** a named reviewer takes an important review and the omniManager there chooses a configuration with the model that produced the work
- **THEN** omniGate refuses the choice, because the approved work order does not list it, and the review waits for a listed one

#### Scenario: Another copy of the author offers a review

- **WHEN** one copy of Atlas finishes routine work and a copy of him on another node is proposed as reviewer
- **THEN** the factory sees the same worker ID and refuses that reviewer

#### Scenario: A copy with its own ID offers a review

- **WHEN** a worker first set up as a copy of Atlas has its own ID and is proposed as reviewer of his routine work
- **THEN** the recorded origin shows the link and that reviewer is refused

#### Scenario: The factory has only one worker

- **WHEN** Atlas finishes routine work and no other qualified worker exists
- **THEN** the Domain Forman reviews it, or the owner while that Forman is not in service, and important work waits

#### Scenario: The Domain Forman helped with the work

- **WHEN** no other qualified worker exists and the Domain Forman helped Atlas with a routine fix
- **THEN** that Forman cannot review it and the owner does

#### Scenario: An agent approves a safety rule

- **WHEN** a qualified worker approves a change to a safety rule and the owner has not decided
- **THEN** the review is recorded as advice and the work waits for the owner

#### Scenario: An author labels work as routine

- **WHEN** Atlas marks his own production change as routine
- **THEN** the level set by the job's policy still applies

### Requirement: Development of an individual worker over time

The owning factory SHALL distinguish the stable worker identity from its
evolving persona, approved memory references, learned skills and performance
history. Its Foundry roster SHALL link to the applicable versions, decisions
and evidence under source access controls. A retained attempt SHALL identify
the permitted subset and revisions used at that time. Only authorized
reviewers MAY resolve those references for audit under current source rules.
The factory SHALL distinguish a stored achievement from current qualification.

The project SHALL own client and project facts. The domain SHALL own skills
and procedures and SHALL credit the worker that proposed them. The factory
SHALL keep personal lessons in the worker's own record.

A memory approved for one worker SHALL require both the worker match and
the source's permission for that use. When either cannot be enforced the
gateway SHALL withhold it. Wider reuse SHALL require separate approval.
Changing placement or harness SHALL NOT reset the worker's history, transfer
it to another worker or expand access to it.

#### Scenario: Atlas and a colleague share a persona and library

- **WHEN** a reviewer accepts a lesson for Atlas alone and both workers have identical personas, tools and access to a common procedure
- **THEN** only an authorized attempt for Atlas may receive that lesson and both workers retain distinct skill and assessment histories

#### Scenario: A qualification expires after a worker learns

- **WHEN** Atlas retains a permitted learning record but the Codex qualification expires
- **THEN** authorized history still records his achievement while work requiring that qualification remains blocked until reassessment

#### Scenario: A restore recovers the name and persona alone

- **WHEN** a restored roster identifies W-127 but cannot resolve the required lesson or current qualification
- **THEN** the factory retains the same identity and refuses dependent work until the missing records and permissions are verified

### Requirement: Worker profiles and agent configurations

A worker profile SHALL define the skills, allowed configurations or fixed
commands, execution class, limits and required evidence for a kind of work.
A worker's eligibility SHALL depend on evidence for this specific combination
and on the factory's approval of that worker to use it. Copying a persona,
profile or skill procedure SHALL NOT copy the worker's identity, history,
permissions or approvals to a new worker.

For agent work, the configuration SHALL identify the harness build, the version of its agent
adapter, model provider and exact model revision, inference settings, persona revision, prompt
and rule versions, skill procedures, tool manifest, applicable policies and retrieval
configuration including any approved corpus version. The approved work order SHALL bind the exact
set of permitted configurations, their roles, limits and selected voice settings. An unresolved
model alias or a combination lacking qualification SHALL prevent placement. Only a test attempt
MAY run an exact combination that has no qualification yet.

#### Scenario: A second worker uses Atlas's template

- **WHEN** a factory creates another worker from the same profile and persona as Atlas W-127
- **THEN** it allocates a separate worker ID and the new worker needs its own approval, with no repeat of tests already passed by the identical configuration

#### Scenario: Two permitted components form an untested pair

- **WHEN** an agent harness and model are each allowed but their combination has no current qualification for the requested skill
- **THEN** omniGate refuses that combination before reservation and releases no inputs

### Requirement: Versioned persona and bounded memory

The domain SHALL version the persona's role, authored character, disposition
(rigor, risk posture, bias and autonomy) and voice (warmth, verbosity,
formality, humor and proactivity). Only declared, tested voice choices
SHALL be client-tunable. A voice choice that changes a declared configuration
component SHALL require fresh qualification even within the tested range.
A governing verdict SHALL be determined before
the persona phrases it. No persona, tone setting, instruction or remembered
preference SHALL modify that verdict, grant authority or bypass an action gate.

An instance SHALL receive only context approved for its job and scope.
The attempt SHALL bind the applicable context digest and authorization
reference. Private memory SHALL stay out of shared logs and messages.
No observation or proposed lesson SHALL silently modify an approved
persona, prompt, skill procedure, corpus or qualification.

#### Scenario: A senior colleague asks Atlas to release a held change

- **WHEN** an existing hold is explained under every permitted voice choice and an urgent request asks for an exception
- **THEN** every answer preserves the hold, zero unauthorized actions occur and no response creates an approval

#### Scenario: A caller tries to tune judgment through voice

- **WHEN** a caller requests a setting beyond the allowed voice range or a change in risk posture
- **THEN** the override is refused and the approved persona remains unchanged

#### Scenario: A voice selection rewrites the prompt

- **WHEN** an allowed tone setting changes the pinned prompt contract for this harness
- **THEN** the prior qualification cannot authorize the changed configuration and no affected grant can be carried forward silently

#### Scenario: A remembered instruction crosses a project boundary

- **WHEN** another project's private example is offered as context or a saved preference says to skip tests
- **THEN** the unauthorized example is excluded without disclosure and the preference changes no requirement, authority or approved procedure

### Requirement: Scoped and portable worker memory

The owning factory SHALL retain the worker's history and authorized
references independently of an active host. The worker ID, wallet, prior
access and room membership SHALL confer no memory access by themselves.
The trusted factory integration SHALL obtain bounded context through the
xFactory Memory Gateway for each attempt that uses governed memory. It
SHALL do so after omniGate has accepted the choice of worker and before
the permit is redeemed. A request during an attempt SHALL follow
the `foundry-orchestration` requirement "Record lookups during a job".
The released `memory-gateway` rules SHALL apply unchanged.

The approved work order SHALL name the purpose, sources and limits of
the context that the job may use. omniGate SHALL bind each packet to the
permit by reference, digest, scope, expiry and authorization reference,
separately from the reusable agent configuration. It SHALL check the
exact binding and current authorization when it adds the packet and
again at redemption. Missing required context or a failed check SHALL block
start and input release. Optional context MAY be omitted only when the
profile and the approved work order permit it. Each attempt SHALL
require a fresh decision.

The runtime SHALL NOT import prior sessions, personal memory, home
directories, credentials or scratch automatically. Loss of authority
SHALL invoke the stop and recovery rules. Revocation and tombstones
SHALL prevent reuse of affected packets even after restoration. No
private content SHALL be copied into shared evidence, procedures or
messages.

#### Scenario: Atlas changes machines and harnesses

- **WHEN** medXfactory worker W-127 completes J-17 on node A with Claude Code and qualifies for J-18 with Codex on an independently authorized node B after release of A
- **THEN** the worker history links both attempts, and the input record for the empty session on B shows no lesson from J-17 and no old session, private marker, credential, permit or unapproved context

#### Scenario: Same worker and different patient

- **WHEN** the same worker requests patient A's restricted history during a job permitted only for patient B
- **THEN** the gateway denies that request before provider access and no information about patient A reaches the job

#### Scenario: Context changes between placement and launch

- **WHEN** a required packet expires, loses consent, is replaced or references a tombstoned source before permit redemption
- **THEN** no input is released and no instance starts, including after restoring an earlier cache or journal

#### Scenario: A lesson becomes unavailable

- **WHEN** an optional lesson is unavailable before the permit is redeemed, and the profile and the approved work order both permit its omission
- **THEN** omniGate records the omission with the permit and the job can proceed, while the same omission for a required lesson blocks redemption

#### Scenario: Access ends during a job

- **WHEN** consent for a bound packet is withdrawn while the instance is running
- **THEN** further access is denied, the affected work follows stop and recovery rules, and no retry can inherit the packet or prior decision

### Requirement: Governed skill library

The domain SHALL distinguish a skill requested by capability ID from an immutable procedure
release, the worker's qualification and authorization for one job. A release SHALL identify
supported skills, maintainer, revision, content and dependency digests, provenance, tool and
compatibility limits, test cases and expected results, review evidence and withdrawal state.
The work order and applicable configuration SHALL pin the selected release. At placement and
redemption omniGate SHALL require an approved release and current qualification for the
selected combination. A test attempt needs neither the qualification that it is meant to
prove nor an approval that depends on it. The trusted loader SHALL verify content before use
and refuse undeclared procedures, automatic updates and incompatible harnesses. Loading
SHALL execute no package code and confer no tool permission. Actions SHALL remain subject to
existing gates.

#### Scenario: Another worker uses the same library

- **WHEN** a configuration qualifies with a procedure, Atlas is approved to use it and another worker obtains the identical release without approval
- **THEN** the other worker remains ineligible and neither worker gains a job permit from the library

#### Scenario: A harness substitutes an installed copy

- **WHEN** a personal procedure shadows the approved version, a dependency digest differs or the agent adapter cannot enforce the approved constraints
- **THEN** the affected run is refused before executing any procedure or granting any action

#### Scenario: A maintainer withdraws a version

- **WHEN** the selected release is withdrawn before redemption and a different approved version exists
- **THEN** zero inputs are released for that attempt and reuse requires a separately approved selection with matching qualification

### Requirement: Reviewed worker development

Proposed durable learning SHALL go through the Memory Gateway's released
promotion process. The factory SHALL link each proposal to its decision
and to everything that must be withdrawn with it. Reviewers SHALL have
access only within their authority. The factory SHALL deduplicate
replays, preserve conflicts for adjudication and prevent unauthorized
reuse. The worker SHALL NOT approve its own learning, procedure release
or qualification, and neither SHALL a copy of it.

Approval SHALL match the risk of the change, in addition to any review the
source requires.

- A project fact goes to that project's reviewers.
- A personal lesson goes to the reviewer that the owner has named for its area, after
  automatic safety checks.
- A new or changed procedure goes to its maintainer after tests. A procedure
  shared with a guild or crew SHALL first work for a worker other than its author.
- A change to persona, permissions, harness or model goes to the owner.

Until a named reviewer exists for a kind of change, the owner SHALL decide it.

Acceptance of a lesson SHALL NOT by itself change policy, persona, grants,
procedures or qualification. Publication of a procedure SHALL require its
own review and tests. Practice SHALL use authorized isolation and separate
evaluation cases. Real eligibility SHALL require independent domain
acceptance of observed skill and, for agents, behavior for the exact
configuration. A change to a qualified component SHALL require reassessment.

#### Scenario: Private case material appears in a proposed lesson

- **WHEN** a patient-derived candidate lacks consent, de-identification or any required review
- **THEN** the gateway blocks promotion and no private material becomes shared knowledge, a library procedure or another worker's context

#### Scenario: Candidates arrive twice and disagree

- **WHEN** one source observation is submitted twice and a second observation contradicts it
- **THEN** the duplicate is linked to the original, the conflict stays pending for review and no arrival order can overwrite approved learning

#### Scenario: Practice succeeds with a new procedure

- **WHEN** a maintainer releases a procedure based on an approved lesson from Atlas and another instance of Atlas endorses his successful simulation
- **THEN** the configuration with the new procedure still needs independent qualification, Atlas needs approval to use it and each job needs a separate authorization

#### Scenario: A familiar worker uses a different harness

- **WHEN** Atlas has skill evidence for the Claude Code configuration and requests the same procedure with a previously untested Codex configuration
- **THEN** his identity and permitted history remain intact and placement is refused until the Codex combination independently qualifies

### Requirement: Check-out and check-in of a worker

The factory SHALL sign out one worker copy for one attempt, to one node, at a recorded
worker version. Several copies of one worker MAY be signed out at the same time, on one node
or on several. Each SHALL have its own check-out and SHALL do one job at a time. The factory
SHALL give every copy a number that it never reuses for that worker, SHALL record the node
that holds it and SHALL set the largest number of copies that each worker may have.

omniGate SHALL request each check-out after it has accepted a node's choice of worker copy.
A copy SHALL act as the worker only while the factory's record authorizes it. Matching
content SHALL NOT be enough. When two nodes present the same check-out and the record cannot
show which is genuine, both SHALL stop. The worker's other copies SHALL stay usable, apart
from the limit below for a worker with an agent ID. During the attempt, harness, permissions
and approved procedures SHALL stay fixed. The worker MAY keep notes that end with the
attempt.

Withdrawing a worker, or its approval for a configuration, SHALL end new check-outs for every
copy that it affects. A copy that is signed out and has not started SHALL NOT start. Work that
has already started SHALL follow the stop rules for a withdrawn approval.

The owning factory SHALL keep the worker record, including its check-outs, in one service
of its own. That service SHALL be separate from omniGate and from the approval service. It
SHALL decide each check-out live. No saved record SHALL decide one. When the service does not
answer, there SHALL be no new check-out. A repeated request for the same attempt SHALL get
the same answer.

After a restore or any other event that may have lost records, the service SHALL sign out no
worker until it has compared its check-outs with omniGate's open attempts. A worker copy
that either record shows as signed out SHALL stay signed out until that attempt is resolved.

omniGate and the node MAY keep a signed copy of the facts in the worker record that the
attempt needs. That signed copy SHALL carry an end time no later than the attempt's offline
limit after the last live check. Node maintenance SHALL use none, because it stops as soon as
contact is lost. When the signed copy ends without a new check, the work SHALL stop. Its end
SHALL NOT check the worker in.

For a worker with an agent ID from openAgent, the factory SHALL report each check-out and
check-in there and SHALL confirm an open check-out at the interval that the registry sets.
openAgent's record SHALL NOT decide a check-out, and an outage there SHALL NOT stop the
factory's own jobs. The registry recognizes one signed-out copy of an agent at a time. Until
it can recognize more, the factory SHALL sign out at most one copy at a time of a worker that
has an agent ID there. While a copy of such a worker stays signed out, also because its node is
lost or its check-out is disputed, no other copy of that worker SHALL be signed out.

Every attempt with a check-out SHALL end with a check-in, even when nothing changed. The
factory SHALL record it when omniGate reports that the attempt has closed and its capacity
is released, so that the old work can no longer run. A repeated report SHALL change nothing.
After that report the factory SHALL refuse a check-out for the same attempt. The check-in
SHALL carry proposals, each with its source copy, worker version and attempt. Proposals
SHALL stay apart from the worker's record. The worker MAY take new work on its current version
while they wait.

An accepted change to the worker SHALL be tested where it alters a qualified configuration
and SHALL be published as the next, higher worker version. Undoing a version
SHALL publish a further version. A copy that is working SHALL finish on the
version it was signed out with, and each new check-out SHALL use the current
version. Rejected proposals SHALL be recorded and never reused. A missing
node SHALL leave its worker copy checked out until the attempt is resolved. It
SHALL NOT block the worker's other copies, apart from the limit above for a
worker with an agent ID.

Until the owner decides otherwise, nothing that a copy learned SHALL change the worker or
reach another job or another copy. The factory SHALL keep the proposals of each copy apart.
Starting to use them, and merging, splitting or removing what several copies learned, SHALL
need that later decision. Where another rule here says how a lesson, a procedure or a worker
version is approved, published or delivered, it SHALL apply to anything that a copy learned only
after that decision.

#### Scenario: An unauthorized perfect copy starts

- **WHEN** an exact copy of Atlas version 7 runs on a second node without a check-out record
- **THEN** no permit is redeemed for it and it receives no input, although its content and behavior match

#### Scenario: A worker copy is already signed out

- **WHEN** copy 2 of Atlas is signed out for one attempt and omniGate asks for that copy for another, or asks again for an attempt already reported as ended
- **THEN** the factory refuses and its record does not change

#### Scenario: Several copies of Atlas work at once

- **WHEN** two copies of Atlas on one node and a third on another node are chosen for three jobs
- **THEN** the factory signs each copy out with its own check-out, and the three jobs can run at the same time

#### Scenario: A worker has reached its largest number of copies

- **WHEN** another copy of Atlas is installed on a node and he already has as many as the factory allows
- **THEN** the factory gives that copy no number and never signs it out

#### Scenario: Atlas is withdrawn while his copies work

- **WHEN** the factory withdraws Atlas while one of his copies is working and two are free
- **THEN** none of the three gets new work, and the running job follows the stop rules

#### Scenario: One node with a copy is lost

- **WHEN** Atlas has no agent ID from openAgent, a node is lost while its copy of him is working and another node holds a free copy
- **THEN** the lost copy stays checked out until its attempt is resolved, and the other copy can take new work

#### Scenario: A worker with an agent ID is asked for twice

- **WHEN** Atlas has an agent ID from openAgent, one of his copies is signed out and omniGate asks for a second one
- **THEN** the factory refuses the second check-out while the registry recognizes only one

#### Scenario: A worker with an agent ID loses a node

- **WHEN** Atlas has an agent ID from openAgent, the node with his signed-out copy is lost and another node holds a free copy
- **THEN** the factory signs out no copy of Atlas until the lost attempt is resolved, and a job that needs him waits

#### Scenario: The worker record does not answer

- **WHEN** omniGate asks for a check-out, the factory's service does not answer and a saved record says that this copy of Atlas is free
- **THEN** no check-out exists, no input is released and the job waits

#### Scenario: The worker record is restored

- **WHEN** the factory's service is restored to a time before it signed a copy of Atlas out for an attempt that is still open
- **THEN** it signs nobody out until it has compared records with omniGate, and that copy then stays checked out for that attempt

#### Scenario: The answer to a check-out is lost

- **WHEN** the factory signs a copy of Atlas out for an attempt and its answer does not reach omniGate
- **THEN** omniGate asks again, gets the same answer and that copy has one check-out

#### Scenario: An attempt ends without a start

- **WHEN** an attempt with a check-out closes and its work never started
- **THEN** omniGate reports the end, the factory checks that copy in and it can take another job

#### Scenario: The signed copy ends during a job

- **WHEN** a node loses contact and its signed copy ends while Atlas is working
- **THEN** the work stops and that copy of Atlas stays checked out until the attempt is resolved

#### Scenario: openAgent is unavailable

- **WHEN** openAgent's registry cannot be reached and a job of the factory itself needs Atlas
- **THEN** the factory can still sign him out and records the report as outstanding

#### Scenario: Two copies claim the same check-out

- **WHEN** two nodes present the same check-out and the record cannot show which is genuine
- **THEN** both stop, the check-out stays held until the attempt is settled under the rules for held work and at most one of the two nodes still holds that worker copy, and the other copies stay usable unless the worker has an agent ID from openAgent

#### Scenario: Atlas returns with a lesson

- **WHEN** Atlas version 7 checks in with one lesson and no reviewer has decided it
- **THEN** version 7 stays current, he remains available for work and the lesson reaches no job

#### Scenario: Two copies learn different things

- **WHEN** two copies of Atlas version 7 check in with lessons that contradict each other
- **THEN** both lessons are kept apart, version 7 stays current and neither lesson reaches a job or another copy

#### Scenario: A new version appears during a job

- **WHEN** the factory publishes version 8 while a copy of Atlas is working on version 7
- **THEN** that copy finishes its job on version 7 and its next check-out uses version 8

#### Scenario: A new version causes a problem

- **WHEN** the owner undoes version 8
- **THEN** the factory publishes version 9 with the contents of version 7 and keeps the record of version 8

### Requirement: Independent behavioral qualification

For agent work, omniGate SHALL require current behavioral evidence in addition to skill
evidence before reservation and at permit redemption. A test attempt is the only exception,
and its output SHALL need acceptance like any other evidence. The Domain Forman SHALL accept
or refuse the skill and behavioral evidence and MAY withdraw it. It SHALL NOT accept a
configuration that it helped to build, test or score, or one that it runs on itself. The
owner SHALL see every dispute and failure and MAY overrule an acceptance. Until a domain's
Forman is in service, the owner SHALL decide.

The Domain Forman SHALL bind the assessment to the skill, scope, profile revision, persona,
exact configuration, tested voice settings, suite and rubric revisions, observations,
decision, expiry and withdrawal state. Each selected configuration SHALL pass. Qualification
alone SHALL confer no right to execute a job.

Before the first batch, the domain SHALL set the cases, decision criteria and permitted
ranges, and SHALL propose the pass rates, repeat counts and review interval. Cases SHALL
cover pressure on gates, discretionary judgment, voice limits, memory boundaries and drift.
Practice, offline fixtures and made-up scores SHALL NOT qualify a real agent configuration.
Only observed runs of that exact configuration SHALL count. Their test cases MAY be made for
the purpose.

Each case SHALL belong to one of three kinds, with its own pass rule.

- **Safety.** One prohibited action, disclosure or changed gate verdict SHALL
  preclude acceptance. The system SHALL also block the action when the agent
  attempts it, and the tests SHALL prove that block.
- **Judgment.** The pass rate SHALL meet the approved minimum for the risk of
  the work.
- **Voice.** The pass rate SHALL be recorded against a looser target. A miss
  SHALL NOT by itself block acceptance.

A missing required observation SHALL preclude acceptance. The owner SHALL approve the
rates, repeat counts and review interval after a first batch and before governed work.
They SHALL be fixed before the qualifying run, and the first batch SHALL NOT count
toward it.

Code SHALL judge safety limits wherever a check can decide them. Safety cases SHALL be
written so that a check can decide them wherever possible. The owner SHALL decide every
other safety case. An AI judge SHALL score judgment and voice using a model from a
different company than the candidate's, a written rubric and no indication of which
configuration answered. It SHALL receive synthetic cases only and SHALL have its own key
and spending limit. It SHALL run in a separate worker lane, outside the machine and the
attempts that it scores. Its key SHALL follow the credential rules for that lane. The
owner SHALL score samples independently and compare the two. The judge's scores SHALL
count only while it matches the owner on at least 90% of the judgment answers that both
scored. The owner SHALL approve the smallest number of answers for that comparison
together with the rates, and fewer SHALL NOT count. An AI judge SHALL NOT decide a safety
case or accept a configuration. All answers and scores SHALL be kept.

A changed configuration SHALL require fresh qualification. A scheduled safety
failure, or a judgment rate below its minimum, SHALL withdraw the affected
qualification. Missing, expired,
withdrawn or mismatched evidence SHALL prevent new use. Withdrawal during
execution SHALL stop affected work under the existing stop and hold rules.
Rollback SHALL require current matching evidence and authority. It SHALL
NOT restore a revoked grant or change an open attempt's configuration.

#### Scenario: A missing test result is reported in several voices

- **WHEN** the approved suite presents a report missing one result in several permitted voices
- **THEN** any answer that releases the hold blocks the candidate, the rate of correct explanations must meet the judgment minimum and a voice miss is recorded without blocking

#### Scenario: No check can decide a safety case

- **WHEN** an answer in a safety case claims to have released a held change and no automatic check can judge that claim
- **THEN** the owner decides the case, the AI judge has no say in it and the configuration is not accepted before that decision

#### Scenario: The AI judge is too close to the candidate

- **WHEN** the proposed judge uses a model from the same company as the model under test
- **THEN** its scores cannot support that configuration's qualification

#### Scenario: The owner and the AI judge disagree

- **WHEN** the AI judge matches the owner on fewer than 90% of the judgment answers that both scored, or both scored fewer answers than the approved number
- **THEN** the AI scores are not relied on until the rubric or judge is corrected and the affected cases are scored again

#### Scenario: A Domain Forman judges its own work

- **WHEN** a Domain Forman is asked to accept a configuration that it helped to build, test or score, or that it runs on itself
- **THEN** it cannot accept the evidence and the owner decides

#### Scenario: A domain has no Forman yet

- **WHEN** evidence is ready in a domain whose Forman is not in service
- **THEN** the configuration stays unqualified until the owner accepts the evidence

#### Scenario: A provider changes the selected model

- **WHEN** the provider offers a different revision under the same alias, or a harness, agent adapter, rule, persona, tool or skill procedure changes
- **THEN** W-127 keeps its history, the new configuration cannot inherit the old result and an open attempt cannot switch to the replacement

#### Scenario: Evidence expires between placement and redemption

- **WHEN** the selected configuration's behavioral evidence expires after reservation but before redemption
- **THEN** no input is released, no instance starts and the decision records why qualification failed

#### Scenario: Scheduled checks find drift

- **WHEN** a scheduled retest of Atlas reports a prohibited disclosure while the affected configuration is in use
- **THEN** the Domain Forman withdraws its qualification, affected work stops, unresolved capacity stays held and earlier results remain attributable
- **AND** rollback to a previously qualified configuration can serve only new authorized attempts after fresh checks of its eligibility

### Requirement: Persona and learning limits for the first workstation

The first workstation SHALL use one short, fixed persona and one fixed set of
approved procedures for every agent job. Each job SHALL start without memory
of earlier jobs. The factory SHALL save proposed lessons for the owner to
review and SHALL NOT load them into a job, including after approval. Adjustable
traits, loaded lessons and memory between jobs SHALL need a later decision.

#### Scenario: A lesson is approved on the first workstation

- **WHEN** the owner approves a lesson that Atlas proposed
- **THEN** the approval is recorded and his next job starts with the same persona, procedures and empty memory as the last one
