# T043 · Independent readback of the opt-in profile

Status: record
Kind: verification
Recorded: 2026-12-22 UTC

**The reviewed package landed intact.** A disposable nested fixture ran the four
published checks, ran all five after opting in, then returned to the original four.
This record covers the [Phase 4 task](../tasks.md) only. Pilot adoption, a bundled
edition, managed use and deployment each need their own decision.

## Git evidence

[Proposal #1383](https://github.com/opensoft/openXfactory/pull/1383) preserved the
[ratified commit](../../../openspec/changes/standardize-headless-api-first-factories/review/ratification.md).
[Implementation #1384](https://github.com/opensoft/openXfactory/pull/1384)
merged at 00:07:53 UTC. Both the [code owner](https://github.com/opensoft/openXfactory/pull/1384#pullrequestreview-6450308110)
and [independent reviewer](https://github.com/opensoft/openXfactory/pull/1384#pullrequestreview-6450381541)
approved the synchronized head. All eight required checks and the
[Sonar gate](https://github.com/opensoft/openXfactory/actions/runs/50923346873/job/157223393926)
passed with no unresolved review threads. Earlier dismissed reviews were excluded.

| Observation | Git object or SHA-256 |
| --- | --- |
| Realized merge fetched from `main` | `c2cc187ceb6b17f5733de22473480f633333db33` |
| First parent, landed proposal | `a3970691cb853dfd4c5f12741ae0bd4eba06c34b` |
| Second parent, approved implementation | `96d69ae851c39c306ecd26225d7c0e76d9b40631` |
| Tree shared by the approved head and landed merge | `e7f13b9ad23f9c27f131f83632cc96fa9838ed3b` |
| Provisional package, 56 paths | `f43628df32c2f264da7cc4d250a977f423cb040583caff656d8029503fda5b62` |

GitHub's recursive tree listing was complete. A separate Git fetch confirmed the
parents and tree. Independent of the profile resolver, the reader enumerated the
package directories, four commands and harness from Git, rejected non-regular
entries, and hashed the raw blob bytes. All 56 path and digest pairs matched on
the [reviewed source](provisional-review.md), synchronized head and realized
merge. The package digest covers the compact UTF-8 JSON map sorted by path.

## Separate release and reversal

The published annotated tag `contract-v4.9` resolves through tag object
`0e9a389b0a196e69d25601a37a09ae6941acd4c1` to commit
`149a68990fe054b89def7ab92187e413d5a5b86a`. A separate clean checkout supplied
the four commands. The stack pin and the disposable assembly's Git link both
named that commit. The pin checker returned `PASS` on both sides of the rehearsal.

| Published input | SHA-256 |
| --- | --- |
| `contracts/manifest.yaml` | `9f7c0fdbddf5a706cc4fb0967d97e4a3cb55b239cba8d562a4b82643b5289131` |
| `contracts/releases/contract-v4.9.digests.yaml` | `c9cdb204b53f435f5953b2839c3ae732e46957c21a7634e2c537f44e41e9c363` |

Both files matched the release byte for byte. The 363 release inventory paths
had no overlap with the 56 provisional inputs. The implementation merge changed
nothing under `contracts/`.

| Stage | Observed result |
| --- | --- |
| Undeclared fixture | The four released checks passed without a provisional checkout in the invocation. |
| Explicit opt-in | A fixture-only decision bound the release and landed profile separately. The fifth check produced 53 distinct case receipts and 53 distinct challenges. |
| Controls | The positive control had one submission and one effect. Two submissions and two effects triggered `duplicate-execution` in the negative control. |
| Refusals | A substituted approval digest, a withdrawn package and an omitted required declaration failed before proof creation with `wrong-pilot`, `withdrawn-component` and `missing-declaration`. |
| Rollback | After the fixture opted out, removing only its temporary inputs restored the complete original file map. Four checks passed again. Both source checkouts stayed clean. |

The isolated run used Python 3.12.3 in py-bench. Its synthetic target was
`nested`, the environment was `offline` and the evidence scope was
`fixture-only`. Cleanup and reversal were verified. The original report and
scope are held outside Git. The following digests identify this run. A fresh
challenge generates different receipt bytes.

| Retained artifact | SHA-256 |
| --- | --- |
| Job scope | `d85a29af2050336dfc48f00af9ed8f0b9819621aba8afe7c7bdea0b91c9fdd32` |
| References-only report | `beada7c5d5f7f83c3aa390c1bba22199af0966a585e383574dbbba9cb2965847` |
| Original and restored stack | `6a0b5dd052e9d5b776cdf039b4636bbc6a99316c892de87a87b10405bc1001ca` |

## Repeat the check

Use full Git history and the [locked environment](../quickstart.md). Run
`python3 -m pytest -q tests/headless_profile/test_provisional_release.py` to
recompute the historical package and release checks. The
[candidate tests](../../../tests/headless_profile/test_provisional_candidate.py)
exercise a synthetic release. For the measured two-pin rehearsal, use clean
checkouts at the exact release and landed commits above, a fresh private
`HEADLESS_JOB_ROOT` and a disposable two-level domain in an assembly pinned to
the release. Run [the pack](../../../scripts/headless_profile/pack.py) with the
original stack before adding the durable example, its inventory and the nested
target. Bind both pins and their digests in a separate test-only approval. Require
the fifth command and consume its proof once. Exercise each refusal in a new
output directory. Remove the temporary inputs, restore the original declaration
policy and compare the domain file hashes before rerunning the four commands.
A discrepancy blocks use of the provisional pin.
