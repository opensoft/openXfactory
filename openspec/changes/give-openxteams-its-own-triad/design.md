# Design: openXteams

Status: draft

## What goes where

| Place | Holds |
| --- | --- |
| **openXteams** | The role format, the three Foremen, shared team agents, the team operations and the Hermes adapter |
| **A domain factory** | Its own team agents, policies and escalation rules |
| **openXapproval** | The approval operations and the decision. It never sees how a team is organized. |
| **openXfactory** | The shared contracts that several parts read |
| **The Hermes installers** | How Hermes itself is installed. They stay separate. |

## Decisions

### 1. The Hermes adapter offers two separate interfaces

Hermes runs both the teams and the approval service. Two adapters in two repositories would
mean changing both when Hermes is replaced. So openXteams holds one Hermes adapter with two
interfaces: **team operations** and **approval operations**. They share the connection to
Hermes and nothing else.

openXmind connects openXapproval to the approval interface. openXapproval does not mount
openXteams, because components beside each other may not depend on each other.

### 2. A Foreman leads and does not overrule

Each Foreman takes requests for its team, sends each one to the right agent or calls a
council, follows it until there is an answer, and speaks for the team. It may not decide a
matter that belongs to one of its agents, such as security.

When its agents disagree, a Foreman may settle the matter itself if it is low risk, easy to undo
and belongs to no single agent. It records both answers and its reason first. The owner agreed
to this on December 29, 2026. Everything else goes to a council or a person, as the team's rules
say.

There is one Domain Foreman for each factory, one Tenant Foreman for each client
organization, and one Subject Foreman for each project, patient or customer. A Subject
Foreman may work alone.

### 3. Definitions and running agents stay apart

A role definition says what an agent owns, decides and passes on. The adapter turns it into a
running agent. A definition therefore names no engine, model provider or address.

### 4. A part gets a Triad when it has something to release

There are 15 proposed parts, and three repositories for each would make 45. An empty
repository still needs checks, pins and upkeep. So the layout allows a Triad for any part,
and each is created when the part has working code or definitions of its own and the owner
approves it. openXteams meets this, because factories already define their team roles.

### 5. A repository is not a service

Where code is kept and how it runs are separate choices. A part runs as its own service when it
keeps its own data, holds special permissions or must keep running when others stop. The owner
chose the first five on December 29, 2026:

| Service | Layer | Why |
| --- | --- | --- |
| **openXteams** | xMind | Runs lasting agents and isolates Hermes |
| **openXapproval**, with openXrecord inside | xMind | Holds the most authority and the official records |
| **openXagent** | xMesh | openAgent is already designed as a service |
| **openXmem** | xMesh | Guards access to private information |
| **omniXgate** | xMuscle, inside openXfoundry | Already planned as a service |

omniXmanager is a program on each machine, not a shared service. Every other part starts as a
package. Callers use the same operations either way, so a package can become a service later.

This is the target. Each service is built and deployed under its own change, and none is
deployed by this one.

### 6. The assembly holds the wiring

The assembly already selects one tested version of each part. It also records, in one
**wiring file**, the API version that each part offers, the versions that it needs from others,
and whether each connection is a package call or a service call.

| Question | Answered in |
| --- | --- |
| What does this API do? | The `-spec` repository of the part that offers it. A shared contract stays in openXfactory. |
| Which versions work together? | The assembly's wiring file |
| Where does it run, and with which keys? | Each installation's own private settings |

The assembly selects API versions and does not define what they do. Otherwise a part could
not change or be tested without its parent.

## Risks

| Risk | What we do |
| --- | --- |
| The new repository exists, but callers still use Hermes directly | A check refuses new direct use, and a public list of the remaining ones only shrinks |
| Renaming breaks a released contract | Released names stay until a major release |
| The two interfaces grow together | Each has its own tests, and approval's tests run with no team defined |
| Two services run different versions during an update | A part offers its old API version until no selected caller needs it |
| More repositories slow small changes | Create them one at a time, when there is something to release |

## Still to decide

- Which part gets a Triad after openXteams?
