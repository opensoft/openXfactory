# Service cases for omniGate's minimum list: first draft

Status: draft
Kind: reference
Repository context: openXfactory
Purpose: offer omniGate's own service tests as a first draft of the service cases that
openXfactory has to write.

A release of omniGate may not decide alone which tests it has to pass. The
[ratified rule](../openspec/changes/give-omnigate-its-own-triad/specs/factory-component-assembly/spec.md#requirement-a-release-cannot-lower-its-own-bar)
says that openXfactory publishes a **minimum list** of cases. Task 4.6 of
[that change](../openspec/changes/give-omnigate-its-own-triad/tasks.md) asks for the service cases
before the first service release.

**This page is not that list.** Nothing reads it, and it approves nothing. openXfactory writes the
list and may change or drop anything here.

## What is offered

The first omniGate service was built and tested alone, with made-up parts and machines. Its
[ratified change](https://github.com/opensoft/omniGate-spec/blob/fa6ca682d448e1ac6d663dbe6a9417274e240891/openspec/changes/add-standalone-service/design.md#8-prove-it-with-counted-tests)
has a table of 56 cases. Here each case has the tests that show it, 93 in all, from
[omniGate-code at `6ee2000`](https://github.com/opensoft/omniGate-code/tree/6ee2000a6d102feb00c6dc257440a05831d2f3ba).

The [data file](omnigate-service-cases.json) has what the rule asks for in each case:

| The rule asks for | In the data file |
| --- | --- |
| The digest of its settings and steps | `settings_and_steps` |
| The answer that omniGate must give | `must_be_seen` in words, and the reason of each refusal |
| The number of starts | `starts` |
| The number of input releases | `input_releases`. When one release was answered more than once, `answers_with_input` counts each answer. |
| The number of forbidden attempts | `forbidden_attempts` for refused redemptions, `refused_choices` for refused workers, `other_refusals` for the rest |

The numbers come from three separate runs on December 30, 2026, which all gave the same. A test
can use several services, one after the other. `services` says how many of them gave these numbers.
Some cases also have `told_to_stop`, the machines that were told to stop when they asked for input,
and `refused_service_starts`, the settings with which the service did not start. Zeros are left out,
except for starts and releases.

## What has to change before it can be the list

1. **Four cases are incomplete.** Their tests show less than the table asks for. They are marked
   below, and `missing` in the data file says what is absent.
2. **The steps are code.** They are Python tests in omniGate-code, so a digest changes with every edit
   there, also with a harmless one. The list needs steps that the shared stand-ins can carry out.
3. **The tests look inside.** They read omniGate's database to find the right machine and to check
   records. A case that judges a release from outside can use only the published interface and what
   the stand-ins see. Some results, such as a freed place, may need a new answer from omniGate.
4. **The stand-ins and formats are omniGate's own.** Both are provisional until openXfactory
   publishes the shared ones. The wording of a refusal is provisional too.
5. **The cases on the choice of a worker follow an exception.** Here the machine chooses the worker
   and omniGate checks it. The rules drafted in
   [pull request 1404](https://github.com/opensoft/openXfactory/pull/1404) let omniGate choose. The
   owner allowed the difference for standalone tests only.
6. **There is no list to add them to yet.** Task 2.4 of the same change publishes the first one, for
   the ring rules.

## Questions for openXfactory

| Question | Suggested answer |
| --- | --- |
| Which releases must pass these cases? | Every release that offers the service |
| Where does the list live, and in which format? | Beside the list for the ring rules, in the same format |
| Do the cases on the choice of a worker wait for pull request 1404? | Yes |

## The cases

**Starts** and **Inputs released** are what the stand-ins counted in one service. "0 or 1" means that
the tests or variants of a case differ. No job started twice in any of them.

### One approved job is one job

| Case | Must be seen | Starts | Inputs released |
| --- | --- | --- | --- |
| A normal job | One start, one release of input, one verified result | 1 | 1 |
| The same request sent twice | One job. The second answer equals the first. | 0 | 0 |
| The same operation ID with changed content | A conflict and no second job | 0 | 0 |
| One approved job under two operation IDs **(incomplete)** | One job and one start | 0 | 0 |
| A new approval while an attempt is held, then after a decision | Refused, then one further attempt on the same job | 0 | 1 |
| A job stopped at each point before its start, with its approval still current | No start and no further attempt | 0 | 0 |
| A private job offered to a community ring | Refused before anything is reserved | 0 | 0 |
| A caller without access asks about a job | A refusal that does not say whether the job exists | 1 | 1 |

### Placement

| Case | Must be seen | Starts | Inputs released |
| --- | --- | --- | --- |
| Two jobs for the last place **(incomplete)** | One start | 0 | 0 |
| Two jobs and one fitting worker copy on a machine with room for both | One is placed there. The other one follows once the copy is free. | 1 | 1 |
| A machine with missing or old evidence, or one that reports no fitting worker copy | No reservation | 0 | 0 |

### The machine's choice and the sign-out

| Case | Must be seen | Starts | Inputs released |
| --- | --- | --- | --- |
| A normal job on a machine with three copies of one worker **(incomplete)** | One accepted choice, one sign-out, one start | 0 | 0 |
| Three jobs at once, on two machines, each with its own copy of one worker | Three accepted choices and three starts | 3 | 3 |
| A worker copy after its job ended and was signed in | It can be chosen again | 2 | 2 |
| An executor that is listed but was not tested on this machine | The choice is refused. No release of input. | 0 | 0 |
| A choice for a closed attempt, and a refused choice sent again | Refused. No sign-out, and no choice used up. | 0 | 0 |
| A chosen worker that is unqualified or unapproved, a copy bound to another machine or reported by two, or an unlisted executor | The choice is refused each time. No release of input. | 0 | 0 |
| Two attempts choose one worker copy | One choice is accepted | 0 | 0 |
| A choice of a worker copy whose earlier work is not proven to have ended | Refused, also after a decision closed that attempt | 1 | 1 |
| A chosen worker whose profile is not the one in the permit | Refused. No release of input. | 0 | 0 |
| A machine chooses again after a refusal, then too often, then after an accepted choice | Checked, then refused, then refused | 0 or 1 | 0 or 1 |
| The factory refuses, stays silent, or the job is cancelled or the permit expires meanwhile | No release of input. The reservation is released once, and only after a refusal, the cancellation or the expiry. | 0 | 0 or 1 |
| The factory answers after the attempt closed | No release of input. The worker copy is signed in once. | 0 | 0 |
| A machine returns a permit because no worker fits, uses up its choices, or chooses a copy that the factory refuses | The attempt closes as never started. The job goes to another machine and never back to an unchanged one. | 0 | 0 |

### The release of the input

| Case | Must be seen | Starts | Inputs released |
| --- | --- | --- | --- |
| Approval withdrawn, a stop requested or evidence ended just before the start | No release of input and no start | 0 | 0 |
| A permit that is reused, expired or shown by another machine | Refused each time and recorded. No further start. | 0 | 0 or 1 |
| The answer to a redemption is lost | The same answer and the same choice again until the permit expires. One start at most. | 0 or 1 | 1 |
| The same, but a decision closed the attempt or the machine was out of service meanwhile | The repeat gets no input and is told to stop. No start on that machine. | 0 | 1 |
| The same, and the machine proves that nothing arrived and that it closed the attempt | The attempt closes as never started. A further attempt may follow. | 0 | 1 |
| The same, but the machine has not closed the attempt, and the answer then arrives late **(incomplete)** | No further attempt. One start at most. | 0 | 1 |
| The same one-time value with another choice | Refused and recorded | 0 | 1 |
| A launcher delivers twice, or stays silent | One start at most, and no launcher gets the attempt again | 0 or 1 | 0 or 1 |

### Held attempts, stops and capacity

| Case | Must be seen | Starts | Inputs released |
| --- | --- | --- | --- |
| A machine that received the input and refused it | Its place is free. The attempt waits for a decision. | 0 | 1 |
| A redeemed permit with no report of a start, on a machine that still answers | Held after the start deadline | 0 | 1 |
| A machine cut off after its redemption | The attempt is held and its capacity stays reserved. The alert repeats. | 0 or 1 | 1 |
| A machine that was taken out of service comes back with work still running, or a machine still works on a closed attempt | It is told to stop and gets nothing new | 1 | 1 |
| A machine cannot show that nothing of an attempt remains | Its capacity and worker copy stay taken | 1 | 1 |
| A held attempt is settled by the operator, then by the approver | Refused, then closed. No further attempt without a new approval. | 0 | 1 |
| The approval is withdrawn during the work | The next contact says stop. No further input. | 1 | 1 |
| A stop meets a finished job | One outcome. Capacity is released once. | 1 | 1 |
| A stopped job whose machine proves the end without a result | The attempt closes with no decision | 1 | 1 |

### Results

| Case | Must be seen | Starts | Inputs released |
| --- | --- | --- | --- |
| A result from a closed attempt, or after ring membership ended | Recorded and not used | 1 | 1 |
| A result that the responsible domain has not checked, or rejects, also after a stop | Not verified. The attempt is held, and a rejected result of a stopped job closes it. | 1 | 1 |

### Restarts and restored databases

| Case | Must be seen | Starts | Inputs released |
| --- | --- | --- | --- |
| A restart at each step of a job, also between the choice and the input | The job continues with the same choice. One start at most. | 0 or 1 | 0 or 1 |
| A stop or a refused sign-out for a permit from before a recovery | The attempt is held and its capacity stays reserved | 0 | 0 |
| A database from before a redemption, then a restart | Frozen both times. The old permit is refused, its expiry frees nothing and the job is held. | 0 | 0 or 1 |
| A database from before a stop | The stopped job does not start until its approver confirms it | 0 | 0 |
| A database that has the job and lost its attempt, or has the attempt and lost its choice | One held attempt. No second start, and the worker copy stays blocked. | 1 | 1 |
| A database with attempt 1 of a job while attempt 2 runs on another machine | Proof from the first machine closes nothing. No second start. | 1 | 1 |
| A job sent again during a freeze after a recovery | No job is created, and the answer is that the effect is unknown. The comparison finds the job by its claim. | 1 | 1 |
| A result that arrives during that freeze, or after a lost decision | Recorded, and not verified before the approver confirms the job | 1 | 1 |
| Several lost jobs that used one place and one worker copy | The comparison can be completed. Only work without a proven end keeps its place. | 5 | 5 |
| A backup from before an earlier recovery whose last number is above the mark | Frozen again | 0 | 0 |
| A machine without its journal, or one whose out-of-service note is lost | The freeze ends only after the operator has settled that machine | 0 | 0 |
| A freeze during live work | No new launch and no first redemption. Results, stops and health reports still arrive. | 0 or 1 | 0 or 1 |

### The start of the service

| Case | Must be seen | Starts | Inputs released |
| --- | --- | --- | --- |
| Each wrong mode, identity, key, database or limit in the settings | The service does not start and names the setting | 0 | 0 |

### What the incomplete cases lack

| Case | What is absent |
| --- | --- |
| One approved job under two operation IDs | The table asks for one start. The test ends once the job has one attempt, so nothing starts. |
| Two jobs for the last place | The table asks for one start. The test ends once one place is taken, so nothing starts. |
| A normal job on a machine with three copies of one worker | The table asks for one start. The test ends at the sign-out, so nothing starts. |
| The same, but the machine has not closed the attempt, and the answer then arrives late | The test shows that no further attempt follows. The late answer never arrives in it. |

## Check a digest

Each digest covers the files in `shared_files` and the `files` of the case. In a checkout of
omniGate-code at the commit above, with the path of this data file in `CASES`:

```bash
python3 -c 'import json, sys
d = json.load(open(sys.argv[1]))
case = d["groups"][int(sys.argv[2])]["cases"][int(sys.argv[3])]
print(*sorted(d["shared_files"] + case["files"]), sep="\n")' "$CASES" 0 0 | xargs sha256sum | sha256sum
```

The result is the digest of the first case of the first group. Other numbers give the other cases.
