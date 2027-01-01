# The parts and their proposed names

Status: draft
Kind: reference
Repository context: openXfactory

This is a proposal. It names the parts inside xMind, xMesh and xMuscle and shows which of them
run on an outside system today. The names are not agreed yet, and several parts are not built.

## The parts at a glance

![The parts of xMind, xMesh and xMuscle. Dashed orange boxes run on an outside system, which each box names. The diagram below shows the same parts as text.](proposed-parts.svg)

## How a job moves through them

```mermaid
flowchart TB
    accTitle: The parts of xMind, xMesh and xMuscle with proposed names
    accDescr: xMind holds five parts that decide, xMesh holds five that connect, and xMuscle holds five that do the work. Dashed orange boxes run on an outside system, which the box names. Inside openXfoundry, omniXgate picks a machine, omniXmanager on that machine picks a worker, and the worker uses one executor.
    subgraph mind["xMind: decides"]
        subgraph teams["openXteams · runs on Hermes"]
            formen["The Foremen<br/>Domain, Tenant, Subject"]
            members["Team agents<br/>Led by the Foremen"]
            formen --> members
        end
        approval["openXapproval<br/>Hermes"]
        council["openXcouncil<br/>Claude Code"]
        record["openXrecord<br/>Hermes"]
        planner["openXplanner<br/>Plans the work"]
    end
    subgraph mesh["xMesh: connects"]
        agent["openXagent<br/>Our openAgent"]
        check["openXcheck<br/>GitHub checks"]
        mem["openXmem<br/>Guards memory"]
        router["openXrouter<br/>Sends messages"]
        bridge["openXbridge<br/>Links to tools"]
    end
    subgraph muscle["xMuscle: does the work"]
        journal["openXjournal<br/>Tracks jobs"]
        dispatch["openXdispatch<br/>Picks the engine"]
        ci["openXci<br/>GitHub Actions"]
        engine["openXengine<br/>Each field's tools"]
        subgraph foundry["openXfoundry"]
            gate["omniXgate<br/>Picks the omniXnode"]
            subgraph node["omniXnode"]
                manager["omniXmanager<br/>Picks the worker<br/>Applies safety limits"]
                workers["omniXworkers<br/>Each uses one executor"]
                bot["openXbot<br/>Everyday work"]
                danger["dangerBot<br/>Admin work"]
                safe["safeBot<br/>OpenSandbox"]
                claude["Claude Code<br/>Anthropic"]
                codex["Codex<br/>OpenAI"]
                omnigent["Omnigent<br/>Later"]
            end
        end
    end
    mind <-->|Requests, decisions| mesh
    mesh <-->|Jobs, results| muscle
    dispatch --> foundry
    dispatch --> ci
    dispatch --> engine
    gate --> node
    manager --> workers
    workers --> bot
    workers --> danger
    workers --> safe
    workers --> claude
    workers --> codex
    workers -.-> omnigent
    class formen,members,planner,agent,mem,router,bridge,dispatch,journal,gate,manager,workers,bot,danger ours
    class approval,council,record,check,ci,engine,safe,claude,codex,omnigent outside
    classDef ours fill:#eeedfe,stroke:#534ab7,color:#26215c
    classDef outside fill:#faece7,stroke:#993c1d,color:#4a1b0c,stroke-dasharray:4 3
    style teams fill:#faece7,stroke:#993c1d,color:#4a1b0c,stroke-dasharray:4 3
    style mind fill:#fafafa,stroke:#999999,color:#333333
    style mesh fill:#fafafa,stroke:#999999,color:#333333
    style muscle fill:#fafafa,stroke:#999999,color:#333333
    style foundry fill:#f2f2f2,stroke:#999999,color:#333333
    style node fill:#ffffff,stroke:#999999,color:#333333
```

In both diagrams, **purple** parts are ours. **Dashed orange** parts run on an outside system, named
in the box. The colors do not show how finished a part is. The table below does.

## What exists today

The labels are those of the [other diagrams](README.md#status-labels), on December 29, 2026. Each
one describes the work that the part would take over, not a finished package with that name.

| Part | State |
| --- | --- |
| **openXteams**, **openXapproval**, **openXrecord** | In use, on Hermes |
| **openXcheck**, **openXci** | In use, on GitHub |
| **openXcouncil**, **openXagent**, **openXbot**, **safeBot** | Testing |
| **openXplanner**, **openXrouter**, **openXdispatch** | Testing. Each has a first version in a component's code. |
| **openXmem** | Rules agreed |
| **openXfoundry**, **openXjournal**, **omniXworkers** | Draft |
| **omniXgate**, **omniXnode**, **omniXmanager**, **dangerBot** | Planned |
| **openXbridge** | Proposed |
| **openXengine** | Varies by factory |
| Claude Code as an executor | Testing |
| Codex and Omnigent as executors | Planned |

## How the names work

- **An X marks our version of a neutral product.** openAgent, openBot, omniGate, omniNode,
  omniManager and omniWorker work for anyone. openXagent, openXbot, omniXgate, omniXnode,
  omniXmanager and omniXworker add our settings and connections, never a changed copy.
- **Most parts are packages.** They stay inside openXmind, openXmesh and openXmuscle.
  openXfoundry already has its own repositories.
- **Shared rules and contracts stay in openXfactory.**

## Where this differs from the other diagrams

- Here omniXgate picks the machine, and omniXmanager picks the worker. Under the current draft,
  [omniGate](omnigate.md) picks both.
- Here omniXmanager applies the safety limits to every executor. Under the current draft,
  [openBot](inside-a-job.md) applies them.

The other diagrams stay as they are until those changes are agreed. The names must also match the
[naming proposal](https://github.com/opensoft/openXfactory/pull/1392) before either is final.

[All diagrams](README.md) · Next: [Inside xMind](inside-xmind.md)
