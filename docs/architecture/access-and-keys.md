# Access and keys

Status: draft
Kind: reference
Repository context: openXfactory

Three separate checks stand between a job and anything protected: is this the right
worker, may this machine work, and may this job use this key? Passing one does not pass
another.

```mermaid
flowchart TB
    accTitle: Access and keys
    accDescr: openWallet proves which worker is asking. The Enrollment Broker leases a machine. After xMind approves a job, the credential broker grants use of one key. On the machine, the agent sends calls to openBot's key broker, which gets the key from the vault and calls the model provider. The agent never has the key.
    mind["xMind<br/>Approves the job"]
    subgraph checks["Three checks"]
        wallet["openWallet<br/>Right worker?<br/>draft for workers"]
        enroll["Enrollment Broker<br/>May this machine work?<br/>built, not live"]
        cred["Credential broker<br/>May this job use a key?<br/>rules agreed"]
    end
    subgraph node["<a href='https://github.com/opensoft/openXfactory/blob/main/docs/architecture/inside-the-foundry.md' target='_parent'>omniNode</a>"]
        manager["omniManager<br/>Starts the job<br/>planned"]
        keys["Key broker in openBot<br/>Adds the key to calls<br/>testing"]
        agent["Agent<br/>Never sees the key<br/>testing"]
    end
    vault["Secret vault<br/>Keeps the real key"]
    model["Model provider"]
    mind --> cred
    wallet -->|Proof, by way of omniGate| manager
    enroll -->|Lease| manager
    cred -->|Grant for one job| keys
    manager --> agent
    agent <-->|Call, answer| keys
    vault -->|Key, in memory only| keys
    keys <-->|Call with key| model
    class enroll,keys,agent test
    class wallet,cred draft
    class manager plan
    class mind,vault,model out
    click mind href "https://github.com/opensoft/openXfactory/blob/main/docs/architecture/inside-xmind.md" "Open: Inside xMind"
    click wallet href "https://github.com/opensoft/openXfactory/blob/main/docs/architecture/omniworker.md" "Open: An omniWorker and its parts"
    click enroll href "https://github.com/opensoft/openXfactory/blob/main/docs/architecture/inside-the-foundry.md" "Open: Inside the Foundry"
    click manager href "https://github.com/opensoft/openXfactory/blob/main/docs/architecture/inside-the-foundry.md" "Open: Inside the Foundry"
    click keys href "https://github.com/opensoft/openXfactory/blob/main/docs/architecture/inside-a-job.md" "Open: Inside a job"
    click agent href "https://github.com/opensoft/openXfactory/blob/main/docs/architecture/inside-a-job.md" "Open: Inside a job"
    classDef test fill:#e7efff,stroke:#4767ad,color:#142c5c
    classDef draft fill:#fff0da,stroke:#a46621,color:#60370b
    classDef plan fill:#f2f2f2,stroke:#777777,color:#333333,stroke-dasharray:4 3
    classDef out fill:#ffffff,stroke:#777777,color:#333333
    style checks fill:#fafafa,stroke:#999999,color:#333333
    style node fill:#fafafa,stroke:#999999,color:#333333
```

Click a box to open its diagram, where it has one. [What the colors mean](README.md#status-labels)

This is the proposed design. The enrollment rules are ratified. The rules for a key broker
and for worker wallets are still drafts.

## What each one gives out

| Issuer | Gives | To | Ends when |
| --- | --- | --- | --- |
| **openWallet** | Proof that this is the registered worker | omniGate | The proof expires |
| **Enrollment Broker** | A lease | A machine | It is not renewed |
| **Credential broker** | A grant to use one key | One job | The job or the grant ends |
| **Secret vault** | The key itself | openBot's key broker | The attempt ends |

- **Real keys stay in the vault.** Repositories hold only the name of a key, or properly
  encrypted copies.
- **The worker check is optional.** The draft uses openWallet only for work that needs that
  proof.
- **A worker's main key never goes to a machine.** The job gets a short-lived one.
- **Access is stopped by not renewing it.** A machine that cannot be reached still loses its
  lease when the lease ends.
- **Every use is recorded.** The record names the job and the key reference, never the key.

Some current jobs still receive their key directly until the job ends. The released rules
allow that. The key broker is the planned replacement for agent work.

See the [credential access model](../credential-access-model.md) for the full rules.

[All diagrams](README.md) · Next: [Inside xMuscle](inside-xmuscle.md)
