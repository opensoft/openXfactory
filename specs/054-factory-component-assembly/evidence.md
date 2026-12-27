# Component qualification

Status: record
Recorded: 2026-12-27 UTC

## Parent selections

Each stage initialized only the selected public assemblies recursively.
The parent checker and all 20 component tests passed at each stage after
the local review fixes. The table records the original admission commits.

| Added assembly | Selected commit | Local admission commit |
| --- | --- | --- |
| [openXmuscle](https://github.com/opensoft/openXmuscle/commit/1966e74d72f29ca41fa826ef6619ed3489001781) | `1966e74d` | `aed666eee` |
| [openXmesh](https://github.com/opensoft/openXmesh/commit/c442912d0e918d3dde72992200547a3da00307ab) | `c442912d` | `510289395` |
| [openXmind](https://github.com/opensoft/openXmind/commit/96e8277e5a8c247eda5fc72d6f66010eb59cef3d) | `96e8277e` | `e2145dfe8` |

The selected xMuscle assembly retains the approved Foundry gitlink
`819830ec078a9e82966d4430559a3007dcbfc9f0`. Its [post-merge dependency check](https://github.com/opensoft/openXmuscle/actions/runs/52158984632)
and [post-merge shape validation](https://github.com/opensoft/openXmuscle/actions/runs/52158981065)
passed. The complete candidate contains twelve component repositories.
No previous gitlink changed.

## Local results

- Component and documentation checks passed 165 cases with xMuscle,
  170 with xMesh and 175 with xMind. Each new record is checked against
  the whole-tree pin guard. The tests remove each required member and
  check that both the documentation adapter and the verifier refuse it.
- The combined local run passed 888 tests and 75 subtests without skips.
  It included the component tests, sequencing ledger, manifest digests,
  review lane with its pinned decision core, pin registrations, pin shapes,
  pinned targets, submodule owner tokens, target releases and shape pin.
  The component cases include a clean leg with a correct new digest and an
  extra gitlink, a missing mount with a nearby clone, a duplicate pin field,
  an alternate URL and a second selection outside the approved paths.
- Three redirect cases reproduced a review finding on the original checker.
  The fixed checker binds each existing mount to its own repository and
  rejects all three redirects. Existing revision policies remain in force.
- The initial workflow failed YAML parsing on the pip binary selector.
  The corrected workflow passes actionlint and preserves the locked install
  command.
- All 193 manifest digests verified. The 291-row ledger, code-surface,
  target-release and former-ID checks passed. The pinned OpenSpec corpus
  verifier reported one pre-existing disposition and no new failures.
- Applying the inverse patch of each stage in reverse order in an isolated
  Git index restored the preceding tree exactly. The last reversal restored
  `5d7d36c2a99e24724a2623ff170022583110ee4a`, the tree of the proposal
  at `dd2df26ff`. The separate [recursive checkout rehearsal](../../openspec/changes/split-factory-components/review/qualification.md)
  exercised a child upgrade and full revert.

These results qualify the repository layout. Hosted protection checks
and independent review apply separately to each final main-targeted change.
No implementation has been retired or moved out of the reference stack.
Operational deployment, contract publication and downstream adoption remain
separate decisions.
