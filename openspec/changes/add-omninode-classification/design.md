# Design

## The record

| Field | Values | Meaning |
|---|---|---|
| `owner` | `ours`, `donated` | Who controls the hardware or the account it runs under |
| `use` | `dedicated`, `shared` | Whether anything besides xFactory work uses the machine |
| `admin` | `ours`, `owner`, `both` | Who holds administrator access |

| Example | `owner` | `use` | `admin` | Private work |
|---|---|---|---|---|
| Organization machine that is also a daily workstation | `ours` | `shared` | `ours` | Eligible |
| Organization machine used only for CI | `ours` | `dedicated` | `ours` | Eligible |
| Donor gives a whole machine and administrator access | `donated` | `dedicated` | `both` | Refused |
| Donor shares part of a machine | `donated` | `shared` | `owner` | Refused |

"Eligible" means only that this rule does not refuse the work. Existing release,
trust-tier and lane checks still apply.

## Decisions

### D1. Ownership decides eligibility, not administrator access

A donor can still control the hardware, the hypervisor or the subscription under
a machine that we administer. Administrator access inside the machine does not
remove that. If ownership transfers to the organization, the record changes to
`ours`.

### D2. Groups follow ownership; labels follow use

A runner group controls which repositories may use a runner, so it carries the
ownership boundary. A label only helps a job find a runner and grants nothing,
so it is suitable for `use`. The proposed labels are `node-dedicated` and
`node-shared`.

### D3. The facts live in their own record

GitHub holds only a runner's group and labels. Adding the fields to the
enrollment request would let a host assert its own ownership. A separate record,
approved by the operating organization and keyed by `host_id`, avoids that and
leaves the enrollment shapes unchanged.

### D4. Missing facts are treated as donated and shared

An unclassified machine gets the stricter answer until someone records it.

## Open questions

- **OQ-1.** May a machine we own have `admin: both`, for a workstation whose
  daily user is a local administrator? Recommended: no. Record `ours`, because
  that user acts for the organization.
- **OQ-2.** Amendment A2 says a runner label names the machine, and the machine
  is omniWorker. Recommended: keep the `omniworker` label as it is and amend only
  the prose.
- **OQ-3.** Which repository holds the live records? Recommended: a private one,
  because they name real machines.
- **OQ-4.** What does omniWorker mean? The ratified
  [naming record](../../../docs/omniworker-naming.md) uses it for the worker-host
  software. The draft [architecture diagram](../../../docs/architecture/omniworker.md)
  uses it for a lasting worker, with omniManager running on the omniNode. This
  proposal follows the ratified record until that is decided.
