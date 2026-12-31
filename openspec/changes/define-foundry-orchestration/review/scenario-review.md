# Scenario review

Status: record
Kind: governance
Date: 2026-12-29

This records the review of every scenario in [the shared Foundry
requirements](../specs/foundry-orchestration/spec.md) against the [design](../design.md) and
the drafts for the worker rules, the temporary host record, the model key and openXfoundry.
The first pass covered 62 scenarios. The owner approved every fix it led to on the same day,
and the changed text was read again.

| Result | Scenarios |
| --- | --- |
| Holds as first written | 39 |
| Holds after a fix | 23 |
| New | 28 |
| Total | 90 |

The results apply to the text with this SHA-256:
`11661e386165122e176eeea984a8689ccb3faedff0fd8608a8dc3c84bb0f20fc`.

After a final read of all the drafts that day, the owner approved fixes 23 to 40. The
table below lists the ones that touch this draft. The changed text was read again.

On the evening of December 29 the owner [changed how a worker is
chosen](../design.md#the-later-choice-of-worker). Fixes 41 to 44 carry that change into
this draft. On December 30 the owner decided that [every agent runs inside
openBot](../design.md#every-agent-runs-inside-openbot) for now, and fix 45 carries that. The
owner agreed to the rules behind these five on December 30, from a summary of them.
The exact wording is part of the decision to ratify. The scenarios that they add or change
were compared with the design again.

Later on December 30 the owner decided that a held job
[waits](../design.md#7-hold-what-is-uncertain) before it runs again, that a finished job never
does and that the Foundry owner names a deputy. Fixes 46 to 48 carry that, and their four
scenarios were compared with the design.

A fresh reader then compared all the drafts again and found ten more points. The owner approved
the fix for each on the same day. Fixes 49 to 58 carry them, and the table below lists the ones
that touch this draft. The scenarios that they add or change were compared with the design.

A second independent reader compared the drafts that day and found thirteen points. The owner
approved fixing all of them. Fixes 49 to 58 had already covered three of them and part of a
fourth. Fixes 59 to 66 carry the others, and the table below lists the ones that touch this
draft. The scenarios that they add or change were compared with the design. One point was left
for the owner: whether the rule that every agent runs inside openBot binds every Foundry or only
this one.

Later that day the owner chose [two layers of adapters](../design.md#two-layers-of-adapters). The
choice was offered with the answer to the open point: the shared rules list the checks for every
executor, this Foundry allows only openBot for now and another Foundry may allow another executor.
Fixes 67 and 68 carry it. The scenarios that they add or change were compared with the design.
The exact wording is part of the decision to ratify.

This is a review of the text. No test has run, and nothing here is ratified.

## Fixes

| Fix | What changed |
| --- | --- |
| 1 | Let a test attempt run a setup that has not qualified yet, and say what counts as evidence |
| 2 | Stop running work when an approval, consent, lease, qualification or key grant is withdrawn |
| 3 | Check a worker in only when the old work can no longer run |
| 5 | Mark permit items that do not apply, such as a key grant for a fixed command |
| 7 | Confirm a stop only on the proof that the shared rules accept |
| 8 | Give a diagnosis a class and an approver, and place node maintenance without isolation evidence |
| 12 | End a temporary host record when a lease covers the ring, and name an earlier refusal in its approval |
| 13 | Review and approve a changed repair again |
| 15 | Point to the held-work rules wherever a held attempt is settled |
| 20 | Correct small mismatches between the rules and the designs |
| 21 | Use the names Forman and Formen, as in the naming guide |
| 22 | Add scenarios for rules that had none |
| 23 | Let a temporary host record prove its host to omniGate, and say who creates, changes and stores it |
| 24 | Have the approval service sign the approved work order, and put facts that exist only later in the permit |
| 26 | Let the Foundry owner settle a held job when its approver is gone |
| 29 | Name omniGate's own repositories, its mode in every permit and the minimum list of tests |
| 33 | Close an attempt when a check fails before its permit |
| 37 | State in the rules what only a scenario said, and add a scenario where a rule had none |
| 39 | Send a Forman's objection to the owner who approves the repair |
| 40 | Update lines that later answers had overtaken |
| 41 | Let the omniManager on the node choose the worker and the executor, and let omniGate check that choice |
| 42 | Allow several copies of one worker, each with its own number and check-out |
| 43 | Give a job for a team only to a worker with exactly that installation, team, role and subject |
| 44 | Say that a Forman is the xMan that leads a team, and name the Domain, Tenant and Subject Formen where all three act |
| 45 | Keep every agent inside openBot for now, and record which agent omniManager chose |
| 46 | Let a held job run again only when the first run can no longer be going |
| 47 | Never run a finished job again |
| 48 | Let the Foundry owner's deputy settle a held job when the owner is not available |
| 50 | Say when a job is finished: a closed job is, and a job whose run a time limit stopped is not |
| 52 | Keep an attempt open after a refused check-out when its files could already be read |
| 53 | Let a test attempt skip exactly what the rule on test attempts waives or replaces |
| 54 | Say what the envelope's subject means when the work order names none |
| 55 | Point to the change in omniGate's ratified rule on a machine's proof |
| 57 | Send a held job to the owner when one of the Formen may not take part |
| 58 | Say that only the Foundry uses the runtime contract |
| 59 | Accept a choice only while the attempt is open, so that a cancelled job leaves no worker copy signed out |
| 60 | Let the permit of a test attempt mark the skill references that do not apply to it |
| 63 | Check the factory's approval of the chosen worker again when the permit is redeemed |
| 64 | Say what an installation, a job for a team and the safety limits are |
| 65 | Name one worker copy in the temporary host record, and correct wording that earlier changes left behind |
| 66 | Say when a worker copy is left for a job, how often a node may choose again and when a job waits |
| 67 | List the checks that every executor for agent work must pass, and let each Foundry approve its own list |
| 68 | Give each agent its own tested adapter, and make the adapter part of the configuration |

## Results

The test column names the task that will test the scenario. Tasks marked
openXfoundry are in that repository's `define-foundry-operations` draft.

### Stable Foundry API

| Scenario | Design | Test | Result |
| --- | --- | --- | --- |
| A caller follows a job across a change | [Separate what callers see from what operators see](../design.md#6-separate-what-callers-see-from-what-operators-see) | openXfoundry 3.3 | Holds |
| The caller loses access | [Separate what callers see from what operators see](../design.md#6-separate-what-callers-see-from-what-operators-see) | 3.2, 3.6 | Holds |
| Unsupported interface | [Separate what callers see from what operators see](../design.md#6-separate-what-callers-see-from-what-operators-see) | 3.2 | Holds |
| The effect of a request is unknown | [Separate what callers see from what operators see](../design.md#6-separate-what-callers-see-from-what-operators-see) | 3.2 | Holds |

### Separate collaboration from job authority

| Scenario | Design | Test | Result |
| --- | --- | --- | --- |
| A conversation is replayed | [Communication and execution](../design.md#communication-and-execution) | 3.6 | Holds |
| A worker has no interactive session | [Communication and execution](../design.md#communication-and-execution) | 3.6 | Holds |
| A shared machine has independent permissions | [Communication and execution](../design.md#communication-and-execution) | 3.6 | Holds |
| A session and a worker share a device | [Communication and execution](../design.md#communication-and-execution) | 3.2 | Holds after fix 37 |
| An agent approves its own request | [Communication and execution](../design.md#communication-and-execution) | 3.2 | New, from fix 37 |

### Every attempt belongs to one ring

| Scenario | Design | Test | Result |
| --- | --- | --- | --- |
| A factory uses only its own nodes | [Rings apply from the first job](../design.md#rings-apply-from-the-first-job) | 3.2 | Holds |
| A job names no usable ring | [Rings apply from the first job](../design.md#rings-apply-from-the-first-job) | 2.2, 3.2 | Holds |
| Another owner joins later | [Rings apply from the first job](../design.md#rings-apply-from-the-first-job) | 3.2 | Holds |

### Test attempts produce evidence

| Scenario | Design | Test | Result |
| --- | --- | --- | --- |
| A new configuration is tested | [Test attempts come before evidence](../design.md#test-attempts-come-before-evidence) | 3.11 | Holds after fix 1 |
| Real work is marked as a test | [Test attempts come before evidence](../design.md#test-attempts-come-before-evidence) | 3.11 | Holds |
| A new node takes its first escape test | [Test attempts come before evidence](../design.md#test-attempts-come-before-evidence) | 2.12, 3.11 | Holds after fix 60 |
| The test programs differ from the approval | [Test attempts come before evidence](../design.md#test-attempts-come-before-evidence) | 3.11 | Holds |

### omniManager chooses the worker and omniGate checks the choice

| Scenario | Design | Test | Result |
| --- | --- | --- | --- |
| A node has several copies of one worker | [Placement and evidence](../design.md#placement-and-evidence) | 3.2 | New, from fix 42 |
| A choice fails a check | [Placement and evidence](../design.md#placement-and-evidence), [Let the host redeem a permit before it receives anything](../design.md#3-let-the-host-redeem-a-permit-before-it-receives-anything) | 3.3 | New, from fix 41 |
| A choice arrives after the job was cancelled | [Placement and evidence](../design.md#placement-and-evidence) | 3.3 | New, from fix 59 |
| A choice goes beyond the permit | [Placement and evidence](../design.md#placement-and-evidence) | 3.3 | New, from fix 41 and 45, reworded by fix 65 |
| Only another subject's worker is free | [Placement and evidence](../design.md#placement-and-evidence) | 3.3 | New, from fix 43, reworded by fix 65 |
| No worker on the node fits | [Placement and evidence](../design.md#placement-and-evidence), [Hold what is uncertain](../design.md#7-hold-what-is-uncertain) | 3.2 | New, from fix 41, reworded by fix 52 |

### Executors for agent work pass the same checks

| Scenario | Design | Test | Result |
| --- | --- | --- | --- |
| An agent can skip the action check | [Every agent runs inside openBot](../design.md#every-agent-runs-inside-openbot) | 2.15, 3.2 | New, from fix 67 |
| Another Foundry allows another executor | [Every agent runs inside openBot](../design.md#every-agent-runs-inside-openbot) | 2.15, 3.2 | New, from fix 67 |
| An executor is taken off the list | [Every agent runs inside openBot](../design.md#every-agent-runs-inside-openbot) | 3.2, 3.3 | New, from fix 67 |

### Host-redeemed start permit

| Scenario | Design | Test | Result |
| --- | --- | --- | --- |
| Permission changes after launch | [Let the host redeem a permit before it receives anything](../design.md#3-let-the-host-redeem-a-permit-before-it-receives-anything) | 3.3 | Holds |
| The chosen worker is not signed out | [Let the host redeem a permit before it receives anything](../design.md#3-let-the-host-redeem-a-permit-before-it-receives-anything) | 3.2 | New, from fix 41, reworded by fix 52 |
| The worker is withdrawn after the check-out | [Let the host redeem a permit before it receives anything](../design.md#3-let-the-host-redeem-a-permit-before-it-receives-anything) | 3.3 | New, from fix 63 |
| A permit is misused | [Let the host redeem a permit before it receives anything](../design.md#3-let-the-host-redeem-a-permit-before-it-receives-anything) | 3.3 | Holds |
| The answer to a redemption is lost | [Let the host redeem a permit before it receives anything](../design.md#3-let-the-host-redeem-a-permit-before-it-receives-anything) | 3.3 | Holds |
| A work order changes after approval | [Let the host redeem a permit before it receives anything](../design.md#3-let-the-host-redeem-a-permit-before-it-receives-anything) | 3.2 | Holds after fix 5, 24, 37 and 67 |
| A work order was not signed | [Let the host redeem a permit before it receives anything](../design.md#3-let-the-host-redeem-a-permit-before-it-receives-anything) | 2.2, 3.2 | New, from fix 24 |
| A work order lists an executor that is not allowed | [Every agent runs inside openBot](../design.md#every-agent-runs-inside-openbot) | 2.2, 3.2 | New, from fix 45, reworded by fix 67 |
| A launch arrives without a valid permit | [Let the host redeem a permit before it receives anything](../design.md#3-let-the-host-redeem-a-permit-before-it-receives-anything) | 3.2 | Holds |
| Files arrived before redemption | [Let the host redeem a permit before it receives anything](../design.md#3-let-the-host-redeem-a-permit-before-it-receives-anything) | 3.2 | Holds after fix 7 and 52 |
| A permit expires unredeemed | [Let the host redeem a permit before it receives anything](../design.md#3-let-the-host-redeem-a-permit-before-it-receives-anything), [Hold what is uncertain](../design.md#7-hold-what-is-uncertain) | 3.3 | Holds after fix 41 |

### Time limit for a host that loses contact

| Scenario | Design | Test | Result |
| --- | --- | --- | --- |
| A running host loses contact | [Hold what is uncertain](../design.md#7-hold-what-is-uncertain) | 3.2, 3.7 | New, from fix 22 |
| A laptop sleeps past its limit | [Hold what is uncertain](../design.md#7-hold-what-is-uncertain) | 3.7 | Holds after fix 20 |

### Temporary host record for first tests

| Scenario | Design | Test | Result |
| --- | --- | --- | --- |
| The temporary record expires | [The temporary host record](../design.md#the-temporary-host-record) | 3.8 | Holds after fix 12 |
| The record is withdrawn during a job | [The temporary host record](../design.md#the-temporary-host-record) | 3.8 | Holds after fix 2 |
| A record is used outside its limits | [The temporary host record](../design.md#the-temporary-host-record) | 3.2, 3.8 | Holds after fix 42 |
| Another automated job is running | [The temporary host record](../design.md#the-temporary-host-record) | 3.8 | Holds |
| A governed host holds a record | [The temporary host record](../design.md#the-temporary-host-record) | 3.2 | Holds |
| A lease was revoked earlier | [The temporary host record](../design.md#the-temporary-host-record) | 3.2 | New, from fix 12 |
| A lease becomes available | [The temporary host record](../design.md#the-temporary-host-record) | Temporary host record 2.2 | Holds after fix 12 |

### Replaceable launcher

| Scenario | Design | Test | Result |
| --- | --- | --- | --- |
| A launcher delivers the same attempt twice | [Keep the launcher contract small](../design.md#4-keep-the-launcher-contract-small) | 3.2 | Holds |
| Launch acknowledgement is lost | [Keep the launcher contract small](../design.md#4-keep-the-launcher-contract-small), [Hold what is uncertain](../design.md#7-hold-what-is-uncertain) | 3.2 | Holds |
| A launcher cannot list what it holds | [Keep the launcher contract small](../design.md#4-keep-the-launcher-contract-small) | 3.2 | Holds after fix 15 |

### Approved agent, model and spending choices

| Scenario | Design | Test | Result |
| --- | --- | --- | --- |
| A job chooses an approved agent and model | [Choose the agent and model for a job](../design.md#choose-the-agent-and-model-for-a-job) | 3.2 | Holds after fix 5 |
| A team job names two subjects | [Placement and evidence](../design.md#placement-and-evidence) | 2.8, 3.2 | New, from fix 43 |
| A team job names no subject | [Dependencies on other decisions](../design.md#dependencies-on-other-decisions) | 2.8, 3.2 | New, from fix 54 |
| A provider may not see the data | [Choose the agent and model for a job](../design.md#choose-the-agent-and-model-for-a-job) | 3.5 | Holds |
| A paid job has no cap or an unreviewed login | [Choose the agent and model for a job](../design.md#choose-the-agent-and-model-for-a-job) | 3.2 | New, from fix 22 |
| Contact is lost during agent work | [Choose the agent and model for a job](../design.md#choose-the-agent-and-model-for-a-job) | 3.12 | Holds after fix 20 |
| A profile needs a service key | [Choose the agent and model for a job](../design.md#choose-the-agent-and-model-for-a-job) | 3.5 | Holds |

### Record lookups during a job

| Scenario | Design | Test | Result |
| --- | --- | --- | --- |
| An agent needs a record within its scope | [Look up protected records during a job](../design.md#look-up-protected-records-during-a-job) | 3.10 | Holds |
| An agent asks outside its scope | [Look up protected records during a job](../design.md#look-up-protected-records-during-a-job) | 3.10 | Holds after fix 2 |
| The gateway does not answer | [Look up protected records during a job](../design.md#look-up-protected-records-during-a-job) | 3.10 | Holds |
| The route has not been qualified | [Look up protected records during a job](../design.md#look-up-protected-records-during-a-job) | 3.2 | Holds |

### Isolation matches the risk of the job

| Scenario | Design | Test | Result |
| --- | --- | --- | --- |
| A rule sets the level | [Match the isolation to the risk](../design.md#match-the-isolation-to-the-risk) | 3.9 | Holds |
| An administrator job uses approved packages | [Match the isolation to the risk](../design.md#match-the-isolation-to-the-risk) | 3.9 | Holds after fix 20 |
| Outside code needs no administrator rights | [Match the isolation to the risk](../design.md#match-the-isolation-to-the-risk) | 3.2 | Holds |
| No rule fits the job | [Match the isolation to the risk](../design.md#match-the-isolation-to-the-risk) | 3.9 | Holds after fix 21 |
| A Forman does not answer | [Match the isolation to the risk](../design.md#match-the-isolation-to-the-risk) | 3.9 | Holds after fix 21 |
| Only a weaker node is free | [Match the isolation to the risk](../design.md#match-the-isolation-to-the-risk) | 3.9 | Holds |
| A passed test gets old | [Match the isolation to the risk](../design.md#match-the-isolation-to-the-risk) | 3.9 | Holds |
| A job needs more than was tested | [Match the isolation to the risk](../design.md#match-the-isolation-to-the-risk) | 3.9 | Holds |
| A job runs on a stronger level | [Match the isolation to the risk](../design.md#match-the-isolation-to-the-risk) | 3.9 | Holds |
| An agent works with protected data | [Match the isolation to the risk](../design.md#match-the-isolation-to-the-risk) | 3.9 | Holds |

### Privileged work stays in a disposable sandbox

| Scenario | Design | Test | Result |
| --- | --- | --- | --- |
| An agent tries to leave the sandbox | [Give privileged work a disposable sandbox](../design.md#8-give-privileged-work-a-disposable-sandbox) | 3.2 | Holds |
| A runtime asks for more rights | [Give privileged work a disposable sandbox](../design.md#8-give-privileged-work-a-disposable-sandbox) | 2.6, 3.2 | Holds |

### Controlled node maintenance

| Scenario | Design | Test | Result |
| --- | --- | --- | --- |
| The repair changes after approval | [Treat node maintenance as a separate, rare job type](../design.md#9-treat-node-maintenance-as-a-separate-rare-job-type) | 2.7, 3.2 | Holds after fix 13 |
| A repair skips a step | [Treat node maintenance as a separate, rare job type](../design.md#9-treat-node-maintenance-as-a-separate-rare-job-type) | 2.7, 3.2 | Holds after fix 21 and 44 |
| The node is not eligible | [Treat node maintenance as a separate, rare job type](../design.md#9-treat-node-maintenance-as-a-separate-rare-job-type) | 2.7, 3.2 | Holds after fix 8 |

### Independent admission and clearing

| Scenario | Design | Test | Result |
| --- | --- | --- | --- |
| An approval is withdrawn during a job | [Hold what is uncertain](../design.md#7-hold-what-is-uncertain) | 3.2 | New, from fix 2 |
| Another launcher targets a governed host | [Keep the launcher contract small](../design.md#4-keep-the-launcher-contract-small) | 2.3 | Holds |
| An operation is outside the register | [Keep the launcher contract small](../design.md#4-keep-the-launcher-contract-small) | 3.2 | Holds |

### One open attempt per job

| Scenario | Design | Test | Result |
| --- | --- | --- | --- |
| The node is cut off after redemption | [Hold what is uncertain](../design.md#7-hold-what-is-uncertain) | 3.7 | Holds |
| An owner resolves a held job | [Hold what is uncertain](../design.md#7-hold-what-is-uncertain) | 3.2 | Holds after fix 3 |
| A rerun is approved while the host is cut off | [Hold what is uncertain](../design.md#7-hold-what-is-uncertain) | 2.4, 3.7 | New, from fix 46 |
| The earlier work ends during the wait | [Hold what is uncertain](../design.md#7-hold-what-is-uncertain) | 2.4, 3.7 | New, from fix 46 |
| The approver of a held job has left | [Hold what is uncertain](../design.md#7-hold-what-is-uncertain) | 2.13, 3.2 | New, from fix 26, reworded by fix 57 |
| The Foundry owner is not available | [Hold what is uncertain](../design.md#7-hold-what-is-uncertain) | 2.13, 3.2 | New, from fix 48 |
| Only agents approved a held job | [Hold what is uncertain](../design.md#7-hold-what-is-uncertain) | 3.12 | Holds after fix 21 |
| One of the Formen worked on the held job | [Hold what is uncertain](../design.md#7-hold-what-is-uncertain) | 2.13, 3.2 | New, from fix 57 |
| Nobody answers a held job | [Hold what is uncertain](../design.md#7-hold-what-is-uncertain) | 3.7 | Holds |
| A finished job is asked to run again | [Hold what is uncertain](../design.md#7-hold-what-is-uncertain) | 2.4, 3.2 | New, from fix 47, reworded by fix 50 |
| A time limit stopped the run | [Hold what is uncertain](../design.md#7-hold-what-is-uncertain) | 2.4, 3.2 | New, from fix 50 |

### Separate records for a verified, recorded and approved result

| Scenario | Design | Test | Result |
| --- | --- | --- | --- |
| A job finishes and nobody has approved its result | [Placement and evidence](../design.md#placement-and-evidence) | 3.2 | New, from fix 22 |
| A governed host reports directly | [Let the host redeem a permit before it receives anything](../design.md#3-let-the-host-redeem-a-permit-before-it-receives-anything) | 2.14, 3.2 | Holds |
