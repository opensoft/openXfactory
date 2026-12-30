# Design: openXteams

Status: draft

## What goes where

| Place | Holds |
| --- | --- |
| **openXteams** | The role format, shared role definitions, the team operations and the Hermes Agent adapter |
| **A domain factory** | Its own xMen, their worker records, its policies and its escalation rules |
| **openXapproval** | The active approval service with its adapter, and its decisions |
| **openXmem** | Approved memory beyond the small part that travels with a worker |
| **The Foundry** | Where and when a worker runs, and the sandbox around it |
| **openXfactory** | The shared contracts, and the rules that every Forman follows |

## Two programs are called Hermes

| | What it does | Its adapter lives in |
| --- | --- | --- |
| **Hermes Agent** | Runs AI agents, including our teams | openXteams |
| **The Hermes approval service** | Applies policy and records decisions. It [runs no AI model](../../../docs/architecture/approval-service.md). | openXapproval |

openXapproval is the approval service and its adapter together, not a second server in front of it.
Each program has its own adapter and replacement plan, so replacing one leaves the other alone.
The program that runs a Forman never holds a key that can approve work.

## How a team answers

1. A request reaches openXteams, which knows the teams and tracks the request until it is closed.
2. openXteams asks omniXgate for a job, and names the installation, team, subject and role.
3. omniXgate picks the node, and omniXmanager picks the matching worker there.
4. The answer returns through openXteams. If it needs an approval, openXapproval decides.

A standing policy that the owner approved allows team jobs in advance, with a spending cap and an
end date. A job outside it goes to a person, never to a team, so approvals cannot run in a circle.
If the Foundry is down, new questions wait or go to a person.

## Decisions

### 1. The worker record is the master, and a Hermes profile is a copy

In Hermes Agent, an agent is a [profile](https://hermes-agent.nousresearch.com/docs/user-guide/profiles):
one folder with its personality, memory, skills and settings. It is both the definition and the
running copy. An omniXworker keeps those apart, so an xMan can outlive any one program.

| omniXworker | In a Hermes profile |
| --- | --- |
| Worker ID and history | Not there. The factory's record keeps them. |
| Persona | `SOUL.md` |
| Role, authority and limits | Enforced outside Hermes. `SOUL.md` may describe them. |
| Approved memory | `MEMORY.md`, which is small, with the rest in openXmem |
| Learned skills | The skills folder |
| Model and tools | The settings file |

The adapter builds the profile for a job. New memories and skills come back only as suggestions,
and early releases discard them. The factory's existing role files already hold the persona,
authority and memory limits, so they are the starting point for the records.

### 2. Hermes features that would bypass our rules stay off

Hermes can save memories, edit its own skills, start scheduled jobs and use helper agents. Its
documentation also says that a profile is not a sandbox. So the adapter holds learning for
review, turns the scheduler off, and limits or turns off helpers. The worker runs in the
sandbox that omniXmanager chose.

### 3. The check is about calls, not names

Ratified rules name the layers Subject, Tenant and Domain Hermes, and released files have Hermes
in their names. Banning the word would refuse files that we require. The check looks for direct
calls, imports, database access and keys. Each repository runs it on itself, and openXfactory
publishes the combined list of what remains.

### 4. Forman is a title

Each team already has a role that leads it. That role becomes an xMan and holds the title, so no
team grows. The Company Policy Lead, for example, is the Tenant Forman.

A Forman takes requests, sends each to the right xMan or calls a council, follows it until there
is an answer, and speaks for the team. openXteams tracks the request, and each step is a short
job, so one slow request does not block the rest. The owner may name a deputy in advance for when
a Forman is unavailable. The owner agreed on December 29, 2026 that a Forman may
settle a low-risk disagreement and record why. The
[role rules](specs/roles-authority-model/spec.md) list what is out of reach.

### 5. An X name is the same product with our settings

omniXgate is omniGate with this stack's settings and connections. It is not a second program and
has no second set of records. omniXworker, omniXmanager and openXagent follow the same rule for
omniWorker, omniManager and openAgent.

### 6. A part gets a Triad when it has something to release

There are 15 proposed parts, and three repositories for each would make 45. An empty repository
still needs checks, pins and upkeep. So the layout allows a Triad for any part, and each is
created when the part holds working code or definitions of its own and the owner approves it.
openXteams meets this once it holds the role format and the first shared role definitions.

### 7. A repository is not a service

Where code is kept and how it runs are separate choices. A shared part runs as its own service
when it keeps its own data, holds special permissions or must keep running when others stop. The
owner chose the first five on December 29, 2026:

| Service | Layer | Why |
| --- | --- | --- |
| **openXteams** | xMind | Tracks open requests for every team |
| **openXapproval**, with openXrecord inside | xMind | Holds the most authority and the official records |
| **openXagent** | xMesh | openAgent is already designed as a service |
| **openXmem** | xMesh | Guards access to private information |
| **omniXgate** | xMuscle, inside openXfoundry | Already planned as a service |

omniXmanager and the programs that it starts run on each machine and are not shared services.
Callers use the same operations either way, so a package can become a service later. Each service
is built and deployed under its own change, and none is deployed by this one.

### 8. The assembly holds the wiring

The assembly already selects one tested version of each part. It also records, in one
**wiring file**, the API version that each part offers, the versions that it needs from others,
and whether each connection is a package call or a service call.

| Question | Answered in |
| --- | --- |
| What does this API do? | The `-spec` repository of the part that offers it, or openXfactory if another layer uses it |
| Which versions work together? | The assembly's wiring file |
| Where does it run, and with which keys? | Each installation's own private settings |

An assembly cannot see the other layers. It checks its own connections and lists what it still
needs. openXfactory joins the layers and checks the rest. A release may mark a need as not used yet
if that feature is proven to be off, so parts can arrive one at a time.

The assembly selects API versions and does not define what they do. Otherwise a part could
not change or be tested without its parent.

## Risks

| Risk | What we do |
| --- | --- |
| Hermes cannot be held to the worker record | Try one Forman first, before any team moves |
| One Forman serves many projects and falls behind | Each step is a short job. More than one copy may run, once the worker rules allow it. |
| A Forman's machine disappears during a job | The deputy handles new steps, and the held job is settled by the worker rules |
| Teams stop when the Foundry is down | Questions wait or go to a person, and nothing is approved by default |
| Callers still use Hermes directly | A check refuses new direct use, and the list of remaining uses only shrinks |
| One client's information reaches another | Separate workers and memory for each client |
| Two services run different versions during an update | The assembly refuses a version that a selected caller cannot use |
| More repositories slow small changes | Create them one at a time, when there is something to release |

## Still to decide

- Which part gets a Triad after openXteams?
- Does the Hermes Agent adapter move to the Foundry if other workers use Hermes too?
