## Purpose

Turn an approved goal into a checked, approved plan that a factory's own team writes, and track it
until the goal is met.

## ADDED Requirements

### Requirement: The factory's team writes the plan

Each domain factory SHALL name one plan owner for each kind of goal: a role on its team, or a
person. The plan owner SHALL answer for the plan's content. A worker MAY draft a plan as a job, and
only the plan owner SHALL submit it.

Each plan owner SHALL have a named deputy, and each factory SHALL set how soon a plan owner must act
on each kind of notice. When the plan owner has not acted in that time, the deputy SHALL be told and
MAY act as the plan owner. When neither acts in time, the person that the tenant names SHALL be told,
and MAY pause or stop the plan or name another plan owner. An agent SHALL NOT be the deputy of a
person.

openXplanner SHALL hold, check and release plans. It SHALL NOT use an AI model, choose the team's
steps or judge whether a plan is a good one. The same plan under the same rules SHALL always get the
same result.

#### Scenario: A worker drafts a plan
- **WHEN** a worker returns a draft plan that its plan owner has not submitted
- **THEN** openXplanner does not send it for approval

#### Scenario: No plan owner is named
- **WHEN** a goal arrives of a kind for which the factory has named no plan owner
- **THEN** the goal waits for a person, and openXplanner writes no plan for it

#### Scenario: The plan owner is away
- **WHEN** a patient declines a step while the plan owner is away for a week
- **THEN** the deputy is told once the response time has passed, and can submit a new version

### Requirement: A planning tool only drafts

A plan owner MAY use a planning tool to write a draft. An adapter SHALL turn that draft into the
shared plan format, and the plan owner SHALL submit it like any other plan. Replacing the tool SHALL
NOT change a plan that was already submitted.

The tool SHALL NOT start work. Any part of it that starts tasks SHALL be off, and it SHALL hold no
access that can submit or approve a plan, release a step, submit a job, change something outside or
message a participant. A plan owner that is an agent SHALL submit under its own ID and not through
the tool. The tool's own task list SHALL NOT count as the plan or as proof of progress. It SHALL
keep everything that it holds or remembers about each subject apart, under that subject's consent,
access and retention rules.

A worker MAY use such a tool to organize its own step, inside the limits of its job.

#### Scenario: A plan is drafted with an outside tool
- **WHEN** a plan owner's tool splits an idea into six linked tasks
- **THEN** the adapter turns them into a draft plan, and nothing starts until that plan is submitted, checked and approved

#### Scenario: One tool drafts plans for two patients
- **WHEN** a clinic's tool drafts a plan for one patient and then for another
- **THEN** nothing that it learned about the first patient is used or shown in the second draft

#### Scenario: Someone tells the tool to run its tasks
- **WHEN** a command tells the tool to start the tasks in a draft
- **THEN** no job is submitted and nothing outside changes, because the tool has no access to do either

### Requirement: Goals, plans and steps have a shared format

A **goal** SHALL state its ID, its kind, who asked for it, the result that is wanted, its scope, its
limits and which role or person accepts the result. Each factory SHALL publish its kinds of goal. A
goal with more than one possible plan SHALL also name who chooses, as the `plan-choice` rules say.
When a goal comes from the same request as another, or from a step in another plan, openXteams SHALL
link the two from the requests that it tracks.

A **plan** SHALL state its ID, its goal, the layer that it belongs to, its subject if it has one, its
plan owner and deputy, its version, the version that it replaces, its total limits and what it will
not do. It SHALL list at least one step. Each **step** SHALL have an ID that stays the same across
versions, and SHALL be one of these kinds:

- a **job** for one worker, marked team or xMuscle
- an **action** that makes one exact change outside the factory, such as a merge or a sent message
- a **check**, by a tool, a role or a council
- a **decision**, by a role or a person
- a **participant step**, which a person does for the subject
- a **request** to another factory

Each step SHALL state what it must produce, how anyone can tell that it is done, which steps must
finish first, its risk and its limits, including how many times it may run. It SHALL name the kinds
of action that it takes, from a list that its factory publishes. When a step that is unsafe to stop
needs another step in order to go on, such as a refill, that other step SHALL state its latest safe
time, which leaves enough time for a person to act. When a step depends on a template, a protocol or
a standing order, it SHALL name that record and its version. When stopping a step suddenly could
harm a person, it SHALL be marked **unsafe to stop**. Each factory SHALL publish the kinds of action
that must carry that mark. A step SHALL NOT name a machine or an individual worker.

Each step SHALL name the consent that it relies on and the purpose, or say that it needs none. A
consent SHALL be named by its ID, and its current terms SHALL apply. Each factory SHALL publish the
kinds of action that need consent, and MAY make "none" the default for the others. A tenant step
that uses many subjects' private information SHALL name the purpose instead, and SHALL use only the
information of subjects whose consent covers it.

A factory MAY require more fields, and SHALL NOT loosen the shared ones.

#### Scenario: A factory adds its own fields
- **WHEN** codeXfactory requires a test plan for every step that changes code
- **THEN** its plans carry that field and still pass the shared check

#### Scenario: A step hides what it does
- **WHEN** a step named "prepare branch" takes an action that is not on its list, such as a merge
- **THEN** that action is not allowed, whatever the step is called

### Requirement: The team judges and xMuscle does the work

Each job step SHALL be marked **team** or **xMuscle**. The plan owner SHALL choose the mark by what
the step produces, and not by its size:

- **team** when it produces a judgement within a role, such as an approach, a priority or an opinion on a result
- **xMuscle** when it produces finished work, such as code, a drafted letter or test results
- **xMuscle** when it is long or heavy work, such as reading 500 records, even if it changes nothing

A step that needs both SHALL be split. When it cannot be split, it SHALL be marked xMuscle.

A team step SHALL change nothing except its own result. Each factory SHALL publish the kinds of
action and the limits that a team step may have, and openXplanner SHALL refuse a team step that goes
beyond them. A team step SHALL name the role that it needs. Neither kind of job SHALL change
something outside. xMuscle MAY prepare a message or a merge, and a separate action step SHALL send
or make it.

The mark SHALL say who is responsible and SHALL NOT choose a machine or a worker. Both kinds of job
SHALL go through omniXgate.

Whoever did a step SHALL NOT check its result, decide on it or accept it. For an agent, that SHALL
include every copy of it. The worker rules for independent review SHALL then decide who checks
instead, also when nobody else is qualified. That SHALL NOT count as weakening a required check.

#### Scenario: A software change is split
- **WHEN** a project needs a limit on failed sign-ins
- **THEN** a team step chooses the approach, xMuscle steps write the code and run the tests, and the team judges the result

#### Scenario: A team step needs to change code
- **WHEN** a step is marked team and names a kind of action that edits code
- **THEN** openXplanner refuses the plan and names the step

#### Scenario: A letter to a specialist
- **WHEN** a clinic refers a patient to a specialist
- **THEN** a team step decides what the specialist needs to know, an xMuscle step drafts the letter, a clinician approves it, and an action step sends it

#### Scenario: The author would check the work
- **WHEN** the Lead Engineer's agent wrote the code in one step, and the next step is a review by the Lead Engineer
- **THEN** another reviewer does it, because neither that agent nor a copy of it may review its own code

#### Scenario: Nobody else is qualified to check
- **WHEN** a factory has one Lead Engineer agent, which wrote the code, and no other qualified reviewer
- **THEN** the worker rules decide: a Domain Forman or the owner checks routine work, and important work waits

### Requirement: openXplanner checks a plan before anyone approves it

openXplanner SHALL refuse a plan, with every reason that it found, when:

- the goal's approval is withdrawn or expired, or is missing and the single decision below does not apply
- a step lacks a required field or mark, names an unknown kind of action or waits for a step that does not exist
- a job step has no mark, or is marked team and goes beyond what a team step may do
- a step depends on a consent, template, protocol or standing order that is not in force
- a step says that it needs no consent, and its kind of action needs one
- a step names a consent that does not cover its purpose
- the steps wait for each other in a circle
- the steps together exceed the plan's limits, or what the plan may still spend exceeds what is left of the goal's limits
- it is chosen while its goal already has another chosen plan, or does not cover the open steps of the goal's earlier plans
- the plan replaces a version that is no longer the current one

Each factory SHALL publish its required checks as a versioned list that a program can read. Each
entry SHALL name its rule, the kinds of action that it applies to, the check, who or what does it,
its limits, whether it comes before or after the action, and the purpose if it needs consent.
openXplanner SHALL add every check that the list requires as a complete step, and SHALL name the
rule. Nobody SHALL remove or weaken such a check in a plan. A team MAY add more.

A check in a plan SHALL NOT replace a gate that applies when the action happens. That gate SHALL
still apply.

#### Scenario: A required check is missing
- **WHEN** a plan with a merge leaves out the council review that the list requires before a merge
- **THEN** openXplanner adds the review before the merge and names the rule

#### Scenario: Two versions are submitted at once
- **WHEN** versions 2 and 3 both replace version 1, and version 3 is approved first
- **THEN** version 2 is refused, because version 1 is no longer current

#### Scenario: Steps wait for each other
- **WHEN** step 2 waits for step 3 and step 3 waits for step 2
- **THEN** openXplanner refuses the plan and names both steps

### Requirement: The goal is approved before the plan

Planning SHALL start only after the approval service has approved the goal. Work on the steps SHALL
start only after it has approved that exact version of the plan. When a goal has several possible
plans, only the chosen one SHALL be sent for approval. The only exception to this order SHALL be the
single decision below. Before planning starts, openXteams SHALL send the goal through the existing
check for a fixed method, and work that a fixed method covers SHALL NOT need a plan.

One decision MAY approve both the goal and the plan when the plan was submitted with one step and a
standing policy allows it. The plan MAY then be written and checked before its goal is approved, and
nothing SHALL be released until both are. Checks that openXplanner added SHALL NOT count. Both
approvals SHALL be recorded. When the approval service cannot be reached, nothing SHALL count as
approved.

When a ratified rule already accepts another approved record as the breakdown of the work, that
record SHALL count as the plan, and no second plan or approval SHALL be needed.

#### Scenario: A small software change has its own task list
- **WHEN** a ratified change has tasks that can be carried out directly, without splitting it into features
- **THEN** its approved task list counts as the plan, as the release rules already say

#### Scenario: A one-step plan gets a required check
- **WHEN** the team's plan has one step and openXplanner adds a required review
- **THEN** one decision may still approve the goal and the plan

### Requirement: Routine work needs no person

The owner of an installation MAY approve a standing policy in advance. Within its limits, the policy
MAY approve goals, plans, planning jobs such as drafting and simulating, the jobs and actions of an
approved plan, and the acceptance of results. It SHALL name the kinds of goal and action that it
covers, the evidence that accepts a result, and an end date. It SHALL cap the spending on each goal
and the total for each period, across every plan that it approves. Linked goals SHALL count
together. The one exception SHALL be plans that a tenant plan asks for: the policy MAY cap each of
them alone when it names that kind of tenant plan and the largest number of subjects. No team SHALL
approve or change such a policy, for itself or for another team.

A job that matches its approved step and stays inside the step's limits SHALL be approved under the
policy without a person, and so SHALL a planning job inside the policy's limits. An approval that a
rule reserves for a person or a council SHALL still be needed. When a person has refused or
withdrawn the approval of a goal, a standing policy SHALL NOT approve that goal again.

#### Scenario: Routine work under a standing policy
- **WHEN** a goal, its plan, its jobs and its evidence are all inside a standing policy
- **THEN** the work runs from start to finish without waiting for a person, and each approval is recorded

#### Scenario: A plan includes a protected action
- **WHEN** an approved plan has a step that sends medical advice to a patient, and a rule requires a clinician to approve it
- **THEN** the message still waits for the clinician

#### Scenario: A person stopped a routine goal
- **WHEN** a policy approved a goal, a person withdrew that approval, and the team proposes the goal again
- **THEN** a person decides, although the policy still covers that kind of goal

#### Scenario: A recall needs forty small plans
- **WHEN** the policy names medicine recalls, allows up to 50 patients and $5 for each, and a recall needs 40 plans
- **THEN** the policy covers all 40, and their total still counts toward the limit for the period

#### Scenario: A goal is split to stay under a limit
- **WHEN** one request for $500 becomes five goals of $100, and the policy allows $100 for each goal
- **THEN** the five goals are linked and count as $500, so the policy does not cover them

### Requirement: Nobody approves their own plan

A person or agent that wrote, drafted or submitted a plan SHALL NOT approve it in any role. An agent
SHALL NOT approve a goal that it proposed. Each factory SHALL name a second approver for when the
usual approver is the plan's author. When there is none, the plan SHALL wait for one, unless a
standing policy that was approved before the plan was submitted covers it.

#### Scenario: One person holds two roles
- **WHEN** a factory's only approver has also written the plan, and no standing policy covers it
- **THEN** the second approver decides, and the author cannot approve it through the other role

### Requirement: A step is released only when it is ready

Right before each release, openXplanner SHALL check that the goal's approval and the plan's approval
are still valid, that the version is current, that the plan has every check that the list now
requires for actions that are still to come, that every step that must finish first is done, that
nothing holds the step, that every record that it depends on is still in force and that the remaining
limits cover the step. All spending on the goal SHALL count, including on dropped
steps, earlier versions and plans that were stopped.

When the approval of the goal or the plan is withdrawn, no further step SHALL be released, open jobs
SHALL be cancelled and open requests SHALL be ended, except as the next requirement says for steps
that are unsafe to stop.

When the list has gained a check since the plan was approved, openXplanner SHALL add it in a new
version. That version SHALL keep the plan's approval if the added checks are its only change and it
stays inside the approved limits.

#### Scenario: The goal is withdrawn halfway
- **WHEN** the approval of the goal or the plan is withdrawn after two of its five steps are done
- **THEN** no further step is released, and openXteams asks for the running jobs to be cancelled

#### Scenario: A plan is stopped and started again
- **WHEN** a plan spends $80 of its goal's $100, is stopped, and a new plan is submitted for the same goal
- **THEN** the new plan has $20 left

#### Scenario: A rule changes while the plan runs
- **WHEN** a new rule requires a security review before a step that has not been released
- **THEN** openXplanner adds the review, and the step waits for it without a new approval of the plan

### Requirement: A hold stops work without causing harm

A step SHALL be **held** when the consent that it relies on ends or no longer covers it, when a
template, protocol or standing order that it depends on is withdrawn, when its participant can no
longer act for the subject, or when the plan owner pauses it. A held step SHALL NOT be released. If
it is already running, its job SHALL be cancelled, or its participant told that the request has
ended.

A hold SHALL end only when its cause is gone, or when a new version is approved in which the step no
longer depends on that cause. Submitting a new version SHALL NOT end a hold. When the cause is a
consent or a withdrawal for safety, a person SHALL approve every new version, and every plan that
replaces this one, until the hold ends. That person SHALL NOT have written it, and a standing policy
SHALL NOT be enough. A version that only adds a required check SHALL NOT need this.

When a hold ends, the step SHALL start again as a new release with its own ID. That SHALL count as
another run, except when the plan owner paused the step before it had started. A participant SHALL
be asked to agree again. A step that repeats SHALL keep its count, and SHALL state whether missed
time is added at the end.

A step that is marked unsafe to stop SHALL be the exception. When a hold, a cancellation, a dropped
step or the end of the plan reaches it while it is open, that event SHALL be handled as an urgent
answer, with the same list of people, time limits and last resort. The person who takes it decides
how to continue or stop safely. Until then, the plan SHALL NOT tell the participant to stop, and
SHALL tell the participant whom to contact. This SHALL NOT limit the participant's own right to
stop.

That decision SHALL be recorded and passed on to the participant. It SHALL count as approved words
and SHALL NOT need an action step. It SHALL govern the step until a person on the same list changes
it or approves a later version. When the decision waits for an event, such as a test result, it
SHALL say what happens then. If it does not, the event SHALL go to that list, and the decision SHALL
stay in force until someone there decides. While a decision governs the step, the end of a hold
SHALL NOT start the step again.

When a person on that list has already approved the change, together with the words that tell the
participant what to do, it SHALL NOT be handled as an urgent answer.

When consent has ended or no longer covers the step, private information SHALL be used for this only
through an emergency workflow that the factory has declared under the memory gateway's rules. A
factory SHALL declare that workflow before it uses a step that is unsafe to stop.

#### Scenario: A medicine is dangerous to stop suddenly
- **WHEN** a template is withdrawn, and a patient takes a medicine from it that is marked unsafe to stop
- **THEN** the named clinician is told at once, the patient is told whom to contact, and the plan does not tell the patient to stop

#### Scenario: A new version is only submitted
- **WHEN** a plan owner submits a new version while a step is held
- **THEN** the step stays held until that version is approved and no longer depends on the cause

#### Scenario: A patient withdraws consent halfway
- **WHEN** a patient withdraws the consent that three open steps depend on
- **THEN** all three are held, their running jobs are cancelled, and steps that do not depend on that consent continue

#### Scenario: A new version leaves the consent out
- **WHEN** a step is held because consent ended, and a new version says that the step needs none
- **THEN** openXplanner refuses it if that kind of action needs consent, and otherwise a person must approve it

#### Scenario: The named clinician does not answer
- **WHEN** a template is withdrawn at night, and the first clinician on the list does not confirm in time
- **THEN** the next person on the list is told, and then the on-call service

#### Scenario: A clinician changes the dose during a hold
- **WHEN** a clinician decides that a patient should lower the dose slowly, and the withdrawal is then lifted
- **THEN** the patient keeps following the clinician's decision, and the app does not ask for the full dose again

#### Scenario: The test result arrives
- **WHEN** a clinician halves a dose until a blood test on Friday, and does not say what happens after it
- **THEN** Friday's result goes to the clinic's list, and the patient stays on the half dose until someone there decides

#### Scenario: A held step starts again
- **WHEN** a ten-day step was held on days four to six and its cause is gone
- **THEN** the patient is asked to agree again, the three days before the hold still count, and the step says whether three days are added

### Requirement: Each release is sent once

openXplanner SHALL save a release with a fixed ID before anything is sent, whether it is a job, an
action, a request to a participant or a goal for another factory. openXteams SHALL send it through
xMesh under its own identity, and SHALL send the same release with the same ID again until the
receiver confirms that it has it. The receiver SHALL treat a repeated ID as the same release. When
an outside system cannot do that, an unconfirmed action SHALL NOT be sent again or replaced until it
is known whether it happened. When that system cannot show it, the plan owner SHALL try to find out
and record the evidence. When nobody can find out, the outcome SHALL be recorded as unknown, and the
approval service SHALL decide whether a replacement may be sent.

Jobs SHALL go to omniXgate. omniXgate SHALL choose the machine, and omniXmanager SHALL choose the
worker.

A failed step MAY run again without a new version when the step's limits allow another run and
omniXgate reports the earlier job closed. That run SHALL be a new job with its own ID. Attempts
inside one job SHALL follow the Foundry's rules. While a result is missing, unclear or failed, the
steps that come after it SHALL keep waiting, and the plan owner SHALL be told.

A step SHALL stop being tried after two failed starts in a row, unless its factory sets another
number. Every attempt that omniXgate reports as never started SHALL count, except when a temporary
fault or our own cancellation caused it. openXteams SHALL then ask omniXgate to cancel the job, and
the step SHALL NOT be released again until the plan owner records what has changed. Trying it again
SHALL count toward the limit on how many times it may run, and a new version SHALL NOT reset that
count.

#### Scenario: A crash comes between saving and sending
- **WHEN** a release was saved and openXteams stopped before it sent the job
- **THEN** it sends that same job when it starts again, and only one job exists

#### Scenario: Nobody knows whether a message was sent
- **WHEN** an outside system never confirms a message, and a new version would replace it
- **THEN** the replacement waits until the plan owner has recorded what is known, and is approved if that is still unclear

#### Scenario: A release cannot be saved
- **WHEN** a step is ready and its release cannot be saved
- **THEN** nothing is sent

#### Scenario: A step cannot start
- **WHEN** a step's job fails to start twice in a row because a setting is wrong
- **THEN** it is not tried again until the plan owner records what has changed

#### Scenario: A step fails
- **WHEN** step 2 fails and only step 3 waits for it
- **THEN** step 3 keeps waiting, steps that do not depend on step 2 continue, and the plan owner is told

### Requirement: A waiting step shows why

openXplanner SHALL show why each step that has not started is waiting, what it waits for and since
when. It SHALL use these reasons, and SHALL show every one that applies:

| Reason | The step waits for |
| --- | --- |
| **Another step** | A step that must finish first |
| **An approval** | The approval service, a council or a person |
| **An answer** | A participant, or a person whom the team asked |
| **A date** | A time that the plan names |
| **A hold** | The cause of the hold to end |
| **A missing capability** | A worker, machine or tool that can do it |
| **A temporary fault** | Something that is expected to work again without a change |
| **An earlier job or action** | One that it replaces to close, or its outcome to be settled |
| **A limit** | More money, time or runs than the plan still allows |
| **An untested list** | The tenant's list for urgent answers to pass its test |
| **Repeated failure** | The plan owner, after too many failed starts |

A wait SHALL NOT by itself interrupt a person, with one exception. When a step that has a latest
safe time can no longer be tried, has an unknown outcome or is not done by that time, that SHALL be
handled as an urgent answer. One failed try with time and runs left SHALL NOT.

The plan owner SHALL be told of a missing capability, a limit and a repeated failure at once, and of
any other wait only when it lasts longer than the factory allows. The reason SHALL NOT show private
details to anyone who may not see them.

#### Scenario: No machine can do the work
- **WHEN** omniXgate reports that no machine meets a step's needs
- **THEN** the step shows a missing capability, and the plan owner is told

#### Scenario: A refill is stuck
- **WHEN** the job for a refill fails to start twice in a row, and the patient's medicine is unsafe to stop
- **THEN** the clinic's list is told at once, and not only the plan owner

#### Scenario: A service is down for ten minutes
- **WHEN** a step cannot start because a service is briefly down
- **THEN** it shows a temporary fault, and nobody is told unless it lasts longer than the factory allows

### Requirement: Only an approved action step changes something outside

An action step SHALL state the kind of change and what it applies to. Before it is released, the
exact change SHALL be known and SHALL have its own approval, which a standing policy MAY give. It
SHALL be carried out by the external enforcement system that the factory already uses, or through
openXbridge. A job SHALL NOT make such a change. It SHALL return the change that it proposes, for a
later action step.

The requests, reminders, progress checks and notices of an approved participant step SHALL NOT need
action steps of their own.

#### Scenario: A coding job finishes
- **WHEN** a job has prepared a change to a repository
- **THEN** the job returns it, and the merge is a separate action step with its own approval

#### Scenario: The change is not the approved one
- **WHEN** the message to be sent differs from the one that was approved
- **THEN** it is not sent

### Requirement: A changed plan needs a new approval

A change to a plan's steps, their order, a check, a limit or what the plan will not do SHALL make a
new version, and that version SHALL need its own approval, except when openXplanner adds a check
under a new rule and the plan stays inside its approved limits. Progress SHALL NOT count as a
change. The approved version SHALL stay in force until the new one is approved. A plan owner MAY
pause its plan at any time.

A step SHALL count as the same only when its ID and its content are the same in both versions. A
newer version of a record that the step names SHALL NOT by itself make the step different, as long
as what must be done stays the same. A finished or running step that is the same SHALL carry over,
with its count if it repeats. When a new version changes or drops a running job, openXteams SHALL
ask omniXgate to cancel it. A step that replaces it SHALL wait until omniXgate reports that job
closed. A result that arrives after that SHALL be recorded and SHALL NOT be used. When a new version
changes or drops a participant step, the rules for ending a request SHALL apply.

#### Scenario: A step needs more work than planned
- **WHEN** a worker reports that its step needs a second job
- **THEN** the plan owner submits a new version, and the added step waits for its approval

#### Scenario: A machine disappears while its step is replaced
- **WHEN** a new version replaces step 3 while step 3's machine cannot be reached
- **THEN** the replacement waits until the old job is closed, so two workers never do the same work

### Requirement: A plan ends with an accepted result

A plan SHALL be finished only when every step is done, every required check has passed and the
result is accepted by the role or person that the goal names, or by a standing policy that names the
evidence. openXplanner SHALL NOT accept a result. An agent that worked on the plan SHALL NOT accept
its result. When a plan is finished or stopped, every open job SHALL be cancelled and every open
request ended. A plan that is stopped early SHALL record who stopped it, why and which steps were
done.

#### Scenario: Every step is done but the goal is not met
- **WHEN** every step is done and the result is refused
- **THEN** the plan stays open until it gets a new version or is stopped

### Requirement: openXplanner keeps no separate records

openXplanner SHALL be a package in openXmind that openXteams calls, and SHALL become a service only
through a reviewed change. Plans, versions, estimates, choices, checks, releases and results SHALL
be kept in the approval service's records, under the access limits of the layer that owns the plan.
openXplanner SHALL work out progress from those records. It SHALL hold no key that can approve work.

openXteams SHALL call openXplanner at once when a result, an answer, an approval or a withdrawal
arrives, and when a time in the plan is reached. openXteams SHALL track the request, openXplanner
the plan, and omniXgate each job, its attempts and how each one ended. None of them SHALL keep a second copy of
another's status as the official one.

#### Scenario: openXteams restarts
- **WHEN** openXteams stops and starts again in the middle of a plan
- **THEN** openXplanner reads the records and continues, and no finished or running step starts again

### Requirement: Another factory plans its own part

A request step SHALL send another factory a goal with its limits and the list of goals that led to
it. That factory SHALL approve the goal under its own rules and plan it with its own team. It SHALL
refuse a goal when one of its own open goals on that list would then wait for itself, and when the
list is longer than the limit that it publishes. The first plan SHALL see only
the status, the cost and the result that the two factories agreed to share, and the cost SHALL count
against its limits. When the first plan drops the step, is stopped or loses its approval, openXteams
SHALL ask the other factory to stop, and that factory SHALL decide how to stop safely.

#### Scenario: A campaign needs a software change
- **WHEN** a plan in adXfactory needs a change that codeXfactory makes
- **THEN** codeXfactory receives a goal and its own team plans the work
- **AND** adXfactory's plan waits for the result and cannot change codeXfactory's steps

#### Scenario: Two factories would wait for each other
- **WHEN** codeXfactory's plan for that change asks adXfactory for the finished campaign, which is waiting for the change
- **THEN** adXfactory refuses it, because its own goal would wait for itself

#### Scenario: Help goes back to the first factory
- **WHEN** opsXfactory asks codeXfactory for a fix, and codeXfactory asks opsXfactory for a test deployment that does not wait for the fix
- **THEN** opsXfactory may accept it
