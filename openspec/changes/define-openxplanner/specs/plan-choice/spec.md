## Purpose

Let a goal have several possible plans, so that people can compare them with estimates, choose one
and switch to another when the first one does not work.

## ADDED Requirements

### Requirement: A goal can have several possible plans

A plan SHALL be in one of these states:

| State | Meaning |
| --- | --- |
| **Draft** | It is being written, or it has not passed openXplanner's checks |
| **Possible** | It passed the checks and can be offered, compared and chosen |
| **Set aside** | It is kept for later, with a reason |
| **Chosen** | It was picked, or it is the only plan. It waits for approval, or for the active plan to stop |
| **Active** | It is approved and releases its steps |
| **Finished** or **stopped** | It was active and has ended, as the `work-planning` rules say |
| **Archived** | It is no longer considered, with a reason |

An approved goal MAY have several possible plans. A goal SHALL have at most one chosen and one
active plan at a time, and only the active one SHALL release steps. An active plan whose approval is
withdrawn SHALL count as stopped. A chosen plan whose approval is refused or withdrawn SHALL be set
aside. When the goal is met or withdrawn, its plans that never became active SHALL be archived.

Drafting, checking and simulating plans SHALL be planning work. It MAY start once the goal is
approved, or earlier where the single decision in the `work-planning` rules allows it. It SHALL
change nothing outside and SHALL count toward the goal's limits. Each factory SHALL set how many
possible plans one goal may have.

#### Scenario: A patient has three possible plans
- **WHEN** a goal to lower a patient's blood pressure has three plans that passed the checks
- **THEN** all three can be compared, and none of them has sent a job, a message or a request

#### Scenario: Comparing plans uses up the money
- **WHEN** a goal's limit is $100, and drafting and simulating its plans cost $15
- **THEN** $85 is left for the plan that runs

### Requirement: An estimate is never a fact

A simulation SHALL be run by the team or by a job, and not by openXplanner, which SHALL only keep
and show its result. Each estimate SHALL state the version of the plan, the starting values and when
they were measured, the assumptions, the method and its version, and how uncertain it is.

An estimate SHALL be marked as an estimate wherever it appears. It SHALL NOT count as a result, as
proof that a step is done, as an approval or as a reason to skip a check. A simulation that uses
private information SHALL need consent for that purpose, like any other step.

An estimate SHALL be out of date when its plan changes, or when a starting value has changed too
much or is too old. Each factory SHALL publish how much and how old that is. A plan with an estimate
that is out of date SHALL NOT be chosen until the estimate is made again or removed. Where a person
must check the plan first, that check SHALL then be done again.

Estimates SHALL be compared only when they use the same measure of the goal and the same starting
values. A score that combines several wishes, such as cost and speed, SHALL show each part and the
weight that it was given. It SHALL be advice and SHALL NOT choose a plan. A serious risk SHALL be
shown beside the score and SHALL NOT be hidden inside it.

#### Scenario: A new measurement arrives
- **WHEN** a patient's blood pressure has changed by more than the factory allows while three plans are being compared
- **THEN** the old estimates are out of date, and none of the plans can be chosen on them

#### Scenario: A small daily change
- **WHEN** a home reading differs a little from the starting value, within what the factory allows
- **THEN** the estimates stay valid and the patient can still choose

#### Scenario: The best score has a serious risk
- **WHEN** the plan with the highest score also has the most serious side effect
- **THEN** that risk is shown next to the score, and the plan is not chosen by itself

### Requirement: Choosing is not approving

When a goal has one possible plan, and its plan owner asks for no others, that plan SHALL go to
approval without a choice. Before a second plan is offered, the goal SHALL name the person who
chooses, a deputy and a response time. That person MAY be the subject or a participant whose basis
allows it. The deputy SHALL have the same right to choose for that subject, and MAY choose only
after the response time has passed. A subject who chooses alone MAY have no deputy. When nobody
chooses in time, the plan owner SHALL be told and nothing SHALL be chosen.

When a goal has more than one possible plan, a person SHALL choose. When the plan owner sets a plan
aside before offering it, that and the reason SHALL be recorded, and an approver who is a person
SHALL see them.

A participant SHALL NOT be shown a plan that still needs a check by a person, or be told that it
exists. A plan that was offered to that participant before MAY still be named to them while they
have access, with its state, whether it is being checked again, and why it was set aside, was
archived or no longer passes a check, but without its old estimates.

Once more than one plan has been offered, the choice SHALL stay with that person, also when only one
plan is left or the chosen one is refused. That person MAY take a choice back until the plan is
active. When a chosen plan gets a new version before it is active, the choice SHALL stand only if
the new version just adds required checks. When an active plan gets a new version, that person SHALL
be told.

A standing policy SHALL NOT choose between plans. It MAY approve the chosen one, unless the rules
for holds need a person. A choice SHALL be recorded with the plans and the estimates that the person
saw. It SHALL NOT count as the plan's approval, or as a participant's agreement to a step.

Until a plan is active, being a participant SHALL NOT let anyone see it, unless it is offered to
that participant to choose from. A person who also has another role, such as approver, SHALL see
what that role allows. When a wrong choice could harm a person, a plan and its estimates SHALL be
offered to a participant only after a person whom the tenant names for this has checked them. The
participant MAY change settings only within the range that this person allowed. Each factory SHALL
publish the kinds of goal to which this applies.

When a plan is approved, the goal's other possible plans SHALL be set aside.

#### Scenario: Routine work has one plan
- **WHEN** a routine goal has one possible plan and a standing policy covers it
- **THEN** it is approved and starts without a person choosing

#### Scenario: A patient chooses
- **WHEN** a patient picks one of three plans that a clinician has checked
- **THEN** the choice is recorded, and nothing starts until that plan is approved and the patient agrees to each of the patient's own steps

#### Scenario: A plan was not checked by a clinician
- **WHEN** a simulated plan for a patient has a high score, and no clinician has checked it
- **THEN** the patient does not see the plan or its score, also after it has been set aside or archived

#### Scenario: An offered plan is being checked again
- **WHEN** a patient was offered a plan, and it needs a new estimate and a new check by a clinician
- **THEN** the patient may be told that it is being checked again, sees no estimate for it, and cannot choose it until the check is done

#### Scenario: Only one plan is left
- **WHEN** a patient was offered two plans, and one of them no longer passes the checks
- **THEN** the patient is told why, and still decides whether to choose the other one

### Requirement: A plan can be set aside or archived

The plan owner MAY set aside or archive a plan that has not been offered. Once a plan has been
offered, the person who chooses SHALL decide that. The plan owner MAY still archive it for safety or
because it no longer passes the checks, and SHALL tell that person why. Each of these SHALL have a
reason.

A plan that is set aside SHALL have a time to look at it again, except when it is kept in case the
active plan needs to be replaced. When that time comes, the plan owner SHALL be told in the normal
way.

An archived plan SHALL stay readable under its access and retention rules. The plan owner MAY bring
back a plan that was set aside, and so MAY the person who chooses, if it was offered to them. Only
the role that archived a plan, the plan owner or the person who chooses, MAY bring it back, and only
while its goal is open. Each SHALL give a reason.

When a plan was set aside, archived or stopped for safety, nobody SHALL bring it back or copy it
until the plan owner has recorded that the cause is gone, or how the copy avoids it. When that was
the reason, or when a person refused or withdrew the approval of the plan or of the one it was copied
from, a person who did not write it SHALL approve it, and a standing policy SHALL NOT be enough. That
person SHALL see why it was set aside, archived, stopped or refused, or lost its approval.

Before a plan that was set aside or archived becomes possible again, openXplanner SHALL check it
against the rules, records and values of that day. Any check by a person that the plan needed SHALL
be done again. No earlier choice or approval SHALL count.

A plan that was active SHALL NOT be brought back. Any plan that has ended or was archived MAY be
copied into a new draft for the same subject. The copy SHALL name its source and why that ended or
was archived. A plan that is possible, set aside or archived SHALL follow the same consent rules as
an active one.

#### Scenario: A plan waits for a specialist
- **WHEN** a plan is set aside until a specialist has answered, with four weeks to look again
- **THEN** the plan owner is told after four weeks, and the plan is checked again before anyone can choose it

#### Scenario: An archived plan comes back
- **WHEN** a patient brings back a plan that they were offered and archived last month, and the goal is still open
- **THEN** it can be chosen only after openXplanner and a clinician have checked it again with today's values

#### Scenario: A plan was archived for safety
- **WHEN** a patient asks for a plan that they were offered, and the plan owner archived it because of a new safety warning
- **THEN** it stays archived until the plan owner records that the cause is gone, and it is then checked again, and a person must approve it if it is chosen

#### Scenario: A plan was stopped after a bad reaction
- **WHEN** the plan owner copies a plan that was stopped because a medicine harmed the patient
- **THEN** the copy names that reason and how it avoids the harm, and a standing policy cannot approve it

#### Scenario: Approval is withdrawn before a plan starts
- **WHEN** a replacement was approved, and its approval is withdrawn while the old plan still runs
- **THEN** the replacement is set aside, and it needs new checks, a new approval and, if a person chose it, a new choice

#### Scenario: A policy would approve it again
- **WHEN** a person withdrew the approval of a routine plan, and the plan comes back while a standing policy covers it
- **THEN** the policy does not approve it, and a person who did not write it decides

#### Scenario: A template was withdrawn in the meantime
- **WHEN** a plan that was set aside depends on a template that has since been withdrawn
- **THEN** it does not become possible again

### Requirement: Real results are compared with the estimate

A plan that is offered with an estimate SHALL state what to measure, how often, and how far from the
estimate counts as falling behind. While the plan is active, openXplanner SHALL show each measured
value beside the estimate, with its source and time. A value that a participant reported SHALL be
marked as reported.

When a plan falls behind, the plan owner SHALL be told. The plan SHALL NOT stop, change or switch by
itself. Each measured value SHALL be checked against the factory's published urgent list as soon as
it arrives. A value on that list, or one that might mean harm and is not clear, SHALL be handled as
an urgent answer.

#### Scenario: A plan falls behind
- **WHEN** a patient's blood pressure in week four is outside the range that the plan stated
- **THEN** the plan owner is told, and the plan goes on until someone decides otherwise

### Requirement: Switching plans leaves nothing running twice

The plan owner MAY stop an active plan, and the rules for ending a plan and for steps that are
unsafe to stop SHALL apply. A replacement MAY be chosen and approved before that, so that any gap is
short. Before a planned stop, and again when the old plan stops, openXplanner SHALL check the
replacement again, including its approval, its consents, its limits, the age of its estimate and the
rules for holds. It SHALL become active only when it passes, and the plan owner SHALL be told at
once when it does not. What was already spent SHALL still count, and new estimates SHALL start from
the latest measured values.

A new plan SHALL say, for each step of the goal's earlier plans that has started and not ended,
which of its own steps replace that step or could clash with it, or that none does. Those steps
SHALL wait until the old job is closed, the outcome of the old action is settled or the old request
has ended. The other steps SHALL NOT wait. When such an old step is not covered, for example because
it started later, the new plan SHALL release nothing until its plan owner has covered it. That SHALL
NOT count as a change to the plan, but an approver who is a person SHALL be shown it. When an
outcome stays unknown, the approval service SHALL decide, as the `work-planning` rules say.

A step that is unsafe to stop SHALL follow the decision of a person on the tenant's list for urgent
answers, who decides whether it continues, changes or stops. The new plan SHALL take it over only in
a way that a person on that list has approved, and that SHALL NOT wait for the old request to end.
This SHALL NOT limit the participant's own right to stop.

#### Scenario: A medicine plan is replaced
- **WHEN** a plan with a medicine that is unsafe to stop is replaced by another plan
- **THEN** the patient follows the clinician's decision until the new plan takes over in a way that a clinician approved

#### Scenario: A clinician stops the medicine
- **WHEN** a clinician decides during the switch that the patient should stop the medicine after a bad reaction
- **THEN** the medicine does not continue, whatever either plan says

#### Scenario: Consent ends before the switch
- **WHEN** a replacement was approved on Monday, consent is withdrawn on Tuesday and the old plan stops on Wednesday
- **THEN** the replacement does not become active until the rules for holds are met

#### Scenario: A refill is never confirmed
- **WHEN** nobody can find out whether the old plan's refill was sent, and the new plan has a refill and an urgent visit
- **THEN** the visit goes ahead, and only the new refill waits for the approval service to decide
