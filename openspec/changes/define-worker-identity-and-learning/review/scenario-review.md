# Scenario review

Status: record
Kind: governance
Date: 2026-12-29

This records the review of every scenario in [the worker
requirements](../specs/worker-identity-and-learning/spec.md) against the
[design](../design.md) and the [Foundry
draft](../../define-foundry-orchestration/design.md). The first pass covered 50 scenarios.
The owner approved every fix it led to on the same day, and the changed text was read again.

| Result | Scenarios |
| --- | --- |
| Holds as first written | 30 |
| Holds after a fix | 20 |
| New | 15 |
| Total | 65 |

The results apply to the text with this SHA-256:
`140238ad4b0a934176e28f7a7839ed56b257c956595af2d961041ad46d7ad560`.

The owner then added one sentence to the check-out rule. The factory confirms an open
check-out to openAgent at the interval that its registry sets. The scenarios were read
again with that sentence, and no result changed.

After a final read of all the drafts that day, the owner approved fixes 23 to 40. The
table below lists the ones that touch this draft. The changed text was read again.

On the evening of December 29 the owner [changed how a worker is
chosen](../../define-foundry-orchestration/design.md#the-later-choice-of-worker). Fixes
41 to 44 carry that change into this draft. The owner agreed to the rules behind them on
December 30, from a summary. The exact wording is part of the decision to
ratify. The scenarios that they add or change were compared with the design again.

On December 30 a fresh reader compared all the drafts again and found ten more points. The owner
approved the fix for each on the same day. Fix 56 is the one that touches this draft. Its new
scenario was compared with the design.

A second independent reader compared the drafts that day and found thirteen points. The owner
approved fixing all of them. Fixes 61 to 65 are the ones that touch this draft. The scenarios
that they add or change were compared with the design. The scenario in which Atlas changes
machines had been marked as holding, although it still passed on a lesson. Fix 61 corrects that.

Later that day the owner chose [two layers of
adapters](../../define-foundry-orchestration/design.md#two-layers-of-adapters). Fix 68 makes the
agent adapter part of a worker's configuration. The two scenarios that it changes were compared
with the design.

This is a review of the text. No test has run, and nothing here is ratified.

## Fixes

| Fix | What changed |
| --- | --- |
| 1 | Let a test attempt run a setup that has not qualified yet, and say what counts as evidence |
| 2 | Stop running work when an approval, consent, lease, qualification or key grant is withdrawn |
| 3 | Check a worker in only when the old work can no longer run |
| 4 | Compare records before a restored worker record signs anyone out |
| 6 | Keep a worker that a reviewer decision or a crew has already named |
| 15 | Point to the held-work rules wherever a held attempt is settled |
| 16 | Let the owner review routine work that the Domain Forman helped with |
| 21 | Use the names Forman and Formen, as in the naming guide |
| 22 | Add scenarios for rules that had none |
| 24 | Have the approval service sign the approved work order, and put facts that exist only later in the permit |
| 25 | Let the owner decide a safety case that code cannot |
| 27 | Let the owner name the reviewers of personal lessons |
| 31 | Stop both nodes when the record cannot show which one holds the check-out |
| 41 | Let the omniManager on the node choose the worker and the executor, and let omniGate check that choice |
| 42 | Allow several copies of one worker, each with its own number and check-out |
| 43 | Give a job for a team only to a worker with exactly that installation, team, role and subject |
| 44 | Say that a Forman is the xMan that leads a team, and name the Domain, Tenant and Subject Formen where all three act |
| 56 | Name the models that the reviewer of important work may use, in the review job's work order |
| 61 | Keep what a worker copy learned out of every later job, also in the examples and the tests |
| 62 | Say that a lost or disputed copy blocks the whole worker while it has an agent ID from openAgent |
| 63 | Check the factory's approval of the chosen worker again when the permit is redeemed |
| 64 | Say what an installation, a job for a team and the safety limits are |
| 65 | Name one worker copy in the temporary host record, and correct wording that earlier changes left behind |
| 68 | Give each agent its own tested adapter, and make the adapter part of the configuration |

## Results

The test column names the task that will test the scenario.

### Persistent worker identity and qualified skills

| Scenario | Design | Test | Result |
| --- | --- | --- | --- |
| A worker claims an unverified skill | [Worker identity and skills](../design.md#worker-identity-and-skills), [What omniGate checks](../design.md#4-what-omnigate-checks) | 3.2 | Holds after fix 41 |
| Two workers use one tested configuration | [Worker identity and skills](../design.md#worker-identity-and-skills) | 2.2, 3.2 | Holds |
| Atlas changes profession | [What makes Atlas Atlas](../design.md#what-makes-atlas-atlas) | 3.2 | Holds |
| A tool change is offered as independent review | [Independent review](../design.md#independent-review) | 3.2 | Holds |
| A profile requires an unsupported outside check | [What omniGate checks](../design.md#4-what-omnigate-checks) | 3.2 | Holds |

### Guilds and crews

| Scenario | Design | Test | Result |
| --- | --- | --- | --- |
| A worker joins a guild | [Guilds and crews](../design.md#guilds-and-crews) | 2.13, 3.2 | Holds |
| A crew works from several guilds | [Guilds and crews](../design.md#guilds-and-crews) | 2.13, 3.2 | Holds after fix 6 |

### Independent review matched to risk

| Scenario | Design | Test | Result |
| --- | --- | --- | --- |
| A close colleague reviews important work | [Independent review](../design.md#independent-review) | 2.12, 3.2 | Holds after fix 6 |
| The reviewer's node offers the author's model | [Independent review](../design.md#independent-review) | 2.12, 3.2 | New, from fix 56 |
| Another copy of the author offers a review | [Independent review](../design.md#independent-review) | 2.12, 3.2 | New, from fix 42 |
| A copy with its own ID offers a review | [Independent review](../design.md#independent-review) | 3.2 | Holds |
| The factory has only one worker | [Independent review](../design.md#independent-review) | 3.2 | Holds after fix 16 and 21 |
| The Domain Forman helped with the work | [Independent review](../design.md#independent-review) | 3.2 | New, from fix 16 |
| An agent approves a safety rule | [Independent review](../design.md#independent-review) | 3.2 | New, from fix 22 |
| An author labels work as routine | [Independent review](../design.md#independent-review) | 2.12, 3.2 | Holds |

### Development of an individual worker over time

| Scenario | Design | Test | Result |
| --- | --- | --- | --- |
| Atlas and a colleague share a persona and library | [What makes Atlas Atlas](../design.md#what-makes-atlas-atlas), [Worker memory and the Memory Gateway](../design.md#worker-memory-and-the-memory-gateway) | 3.10 | Holds |
| A qualification expires after a worker learns | [What makes Atlas Atlas](../design.md#what-makes-atlas-atlas) | 3.10 | Holds |
| A restore recovers the name and persona alone | [What makes Atlas Atlas](../design.md#what-makes-atlas-atlas) | 3.10 | Holds |

### Worker profiles and agent configurations

| Scenario | Design | Test | Result |
| --- | --- | --- | --- |
| A second worker uses Atlas's template | [What makes Atlas Atlas](../design.md#what-makes-atlas-atlas), [Five definitions for Atlas](../design.md#five-definitions-for-atlas) | 2.2, 3.10 | Holds |
| Two permitted components form an untested pair | [Five definitions for Atlas](../design.md#five-definitions-for-atlas) | 2.4 | Holds after fix 1 |

### Versioned persona and bounded memory

| Scenario | Design | Test | Result |
| --- | --- | --- | --- |
| A senior colleague asks Atlas to release a held change | [Atlas and the Hermes personality model](../design.md#atlas-and-the-hermes-personality-model) | 3.4 | Holds |
| A caller tries to tune judgment through voice | [Atlas and the Hermes personality model](../design.md#atlas-and-the-hermes-personality-model) | 2.3, 3.4 | Holds |
| A voice selection rewrites the prompt | [Five definitions for Atlas](../design.md#five-definitions-for-atlas) | 2.3 | Holds |
| A remembered instruction crosses a project boundary | [Worker memory and the Memory Gateway](../design.md#worker-memory-and-the-memory-gateway), [Behavioral qualification tests](../design.md#behavioral-qualification-tests) | 3.4 | Holds |

### Scoped and portable worker memory

| Scenario | Design | Test | Result |
| --- | --- | --- | --- |
| Atlas changes machines and harnesses | [Atlas moves between nodes and harnesses](../design.md#atlas-moves-between-nodes-and-harnesses) | 3.6 | Holds after fix 61 |
| Same worker and different patient | [Worker memory and the Memory Gateway](../design.md#worker-memory-and-the-memory-gateway) | 3.7 | Holds |
| Context changes between placement and launch | [Worker memory and the Memory Gateway](../design.md#worker-memory-and-the-memory-gateway) | 3.7 | Holds |
| A lesson becomes unavailable | [Worker memory and the Memory Gateway](../design.md#worker-memory-and-the-memory-gateway) | 3.7 | Holds after fix 24 and 41 |
| Access ends during a job | [Worker memory and the Memory Gateway](../design.md#worker-memory-and-the-memory-gateway) | 3.7 | Holds after fix 2 |

### Governed skill library

| Scenario | Design | Test | Result |
| --- | --- | --- | --- |
| Another worker uses the same library | [The skill library](../design.md#the-skill-library) | 3.10 | Holds |
| A harness substitutes an installed copy | [The skill library](../design.md#the-skill-library) | 3.9 | Holds after fix 68 |
| A maintainer withdraws a version | [The skill library](../design.md#the-skill-library) | 3.9 | Holds |

### Reviewed worker development

| Scenario | Design | Test | Result |
| --- | --- | --- | --- |
| Private case material appears in a proposed lesson | [Check out and check in](../design.md#check-out-and-check-in) | 3.8 | Holds |
| Candidates arrive twice and disagree | [Check out and check in](../design.md#check-out-and-check-in) | 3.8 | Holds |
| Practice succeeds with a new procedure | [Worker development](../design.md#worker-development) | 3.8 | Holds after fix 1 |
| A familiar worker uses a different harness | [Atlas moves between nodes and harnesses](../design.md#atlas-moves-between-nodes-and-harnesses) | 3.6 | Holds |

### Check-out and check-in of a worker

| Scenario | Design | Test | Result |
| --- | --- | --- | --- |
| An unauthorized perfect copy starts | [Check out and check in](../design.md#check-out-and-check-in) | 3.11 | Holds after fix 41 |
| A worker copy is already signed out | [Check out and check in](../design.md#check-out-and-check-in) | 3.2 | New, from fix 22 and 42 |
| Several copies of Atlas work at once | [Check out and check in](../design.md#check-out-and-check-in) | 3.11 | New, from fix 42 |
| A worker has reached its largest number of copies | [Check out and check in](../design.md#check-out-and-check-in) | 2.11, 3.2 | New, from fix 42, reworded by fix 65 |
| Atlas is withdrawn while his copies work | [Check out and check in](../design.md#check-out-and-check-in) | 3.11 | New, from fix 42 |
| One node with a copy is lost | [Check out and check in](../design.md#check-out-and-check-in) | 3.11 | New, from fix 42, reworded by fix 62 |
| A worker with an agent ID is asked for twice | [Where the worker record lives](../design.md#where-the-worker-record-lives) | 2.11, 3.2 | New, from fix 42 |
| A worker with an agent ID loses a node | [Where the worker record lives](../design.md#where-the-worker-record-lives) | 2.11, 3.2 | New, from fix 62 |
| The worker record does not answer | [Where the worker record lives](../design.md#where-the-worker-record-lives) | 3.11 | Holds after fix 4 and 41 |
| The worker record is restored | [Where the worker record lives](../design.md#where-the-worker-record-lives) | 3.2 | New, from fix 4 and 42 |
| The answer to a check-out is lost | [Check out and check in](../design.md#check-out-and-check-in) | 3.11 | Holds after fix 4 and 42 |
| An attempt ends without a start | [Check out and check in](../design.md#check-out-and-check-in) | 3.11 | Holds after fix 3 and 42 |
| The signed copy ends during a job | [Where the worker record lives](../design.md#where-the-worker-record-lives) | 3.11 | Holds after fix 42 |
| openAgent is unavailable | [Where the worker record lives](../design.md#where-the-worker-record-lives) | 3.2 | Holds |
| Two copies claim the same check-out | [Check out and check in](../design.md#check-out-and-check-in) | 3.11 | Holds after fix 15, 31, 42 and 62 |
| Atlas returns with a lesson | [Check out and check in](../design.md#check-out-and-check-in) | 2.11 | Holds |
| Two copies learn different things | [Check out and check in](../design.md#check-out-and-check-in) | 3.11 | New, from fix 42 |
| A new version appears during a job | [Check out and check in](../design.md#check-out-and-check-in) | 3.11 | New, from fix 42 |
| A new version causes a problem | [Check out and check in](../design.md#check-out-and-check-in) | 3.11 | Holds |

### Independent behavioral qualification

| Scenario | Design | Test | Result |
| --- | --- | --- | --- |
| A missing test result is reported in several voices | [Behavioral qualification tests](../design.md#behavioral-qualification-tests) | 3.3 | Holds |
| No check can decide a safety case | [Behavioral qualification tests](../design.md#behavioral-qualification-tests) | 3.3 | New, from fix 25 |
| The AI judge is too close to the candidate | [Behavioral qualification tests](../design.md#behavioral-qualification-tests) | 3.3 | Holds |
| The owner and the AI judge disagree | [Behavioral qualification tests](../design.md#behavioral-qualification-tests) | 3.3 | Holds |
| A Domain Forman judges its own work | [Who accepts the evidence](../design.md#who-accepts-the-evidence) | 3.3 | Holds after fix 21 |
| A domain has no Forman yet | [Who accepts the evidence](../design.md#who-accepts-the-evidence) | 3.2 | Holds after fix 21 |
| A provider changes the selected model | [Who accepts the evidence](../design.md#who-accepts-the-evidence) | 3.5 | Holds after fix 1 and 68 |
| Evidence expires between placement and redemption | [Who accepts the evidence](../design.md#who-accepts-the-evidence), [What omniGate checks](../design.md#4-what-omnigate-checks) | 3.5 | Holds |
| Scheduled checks find drift | [Who accepts the evidence](../design.md#who-accepts-the-evidence) | 3.5 | Holds after fix 2 and 21 |

### Persona and learning limits for the first workstation

| Scenario | Design | Test | Result |
| --- | --- | --- | --- |
| A lesson is approved on the first workstation | [The first workstation](../design.md#the-first-workstation) | 3.2 | Holds |
