# Component assembly qualification

Status: draft

## Public starting points

On 2026-12-27 the owner authorized creation of four public Triads in order
with verification between projects. The election covered the new projects.
Changes to consumed revisions, component behavior and deployment still have
their usual review and release requirements.

The generator was [openRepoShape at 472b3914](https://github.com/opensoft/openRepoShape/commit/472b3914883bd11bbff3a3ff3efa3125e36191e8).
The following are initial selections, recorded as evidence. Each consuming
repository owns its own pins.

| Project | Assembly commit | Spec commit | Code commit | GitHub validation |
| --- | --- | --- | --- | --- |
| openXfoundry | [819830ec](https://github.com/opensoft/openXfoundry/commit/819830ec078a9e82966d4430559a3007dcbfc9f0) | [038ca815](https://github.com/opensoft/openXfoundry-spec/commit/038ca8154694e10c34a0d17a0a93b826a9a2248b) | [20d510b4](https://github.com/opensoft/openXfoundry-code/commit/20d510b4e0e03664c008baa1734c97ae45cc2f8a) | [Passed](https://github.com/opensoft/openXfoundry/actions/runs/52157395245) |
| openXmuscle | [6f245b96](https://github.com/opensoft/openXmuscle/commit/6f245b96f0211b188e35c130b17f12a9bb892197) | [b24f1fe6](https://github.com/opensoft/openXmuscle-spec/commit/b24f1fe630aa6d8af44b106dfd71817a54e343e0) | [dce66719](https://github.com/opensoft/openXmuscle-code/commit/dce66719e5cbc33e72c2df8f45bfa539d15b7843) | [Passed](https://github.com/opensoft/openXmuscle/actions/runs/52157436748) |
| openXmesh | [c442912d](https://github.com/opensoft/openXmesh/commit/c442912d0e918d3dde72992200547a3da00307ab) | [554ae203](https://github.com/opensoft/openXmesh-spec/commit/554ae203e24e6b841c597f583d310bc3044c779b) | [211f53b0](https://github.com/opensoft/openXmesh-code/commit/211f53b059ce8b35045a26929a402430c2686de2) | [Passed](https://github.com/opensoft/openXmesh/actions/runs/52157577292) |
| openXmind | [96e8277e](https://github.com/opensoft/openXmind/commit/96e8277e5a8c247eda5fc72d6f66010eb59cef3d) | [956c3ae5](https://github.com/opensoft/openXmind-spec/commit/956c3ae57c183d7f4263b951276e246e644ed17b) | [48fd3c69](https://github.com/opensoft/openXmind-code/commit/48fd3c6981719362350bed107e02ef1be327024b) | [Passed](https://github.com/opensoft/openXmind/actions/runs/52157728679) |

A fresh checkout of each assembly passed bootstrap and `make validate`.
Both gitlinks, both role pins and tree digests, and all 11 copied files
per project passed. The twelve remote main commits matched the checkouts.
The initial xMuscle pin references the Foundry. [xMuscle PR #1](https://github.com/opensoft/openXmuscle/pull/1)
proposes the additional mount and an explicit nested-checkout check. Verify
its merged result separately before admitting xMuscle here.

## Offline exercise

A separate local test used four generated Triads, file-only remotes and
a synthetic parent. A new marker in the Foundry code leg left the selected
stack unchanged after the code, Foundry assembly and xMuscle releases. Only
the stack update exposed the marker. The xMind and xMesh gitlinks were
unchanged. Reverting the full update restored the original tree and the
old nested code in a fresh checkout.

Fourteen negative cases refused as expected. They covered a mutable selector,
assembly commit mismatch, wrong product digest, foreign code leg, incorrect
remote, self-reference, parent cycle, private declaration, duplicate product
pin, wrong checkout, leg digest drift, stale workflow reference, modified
copied file and a missing nested checkout with another copy nearby. Final
verification passed after the test mutations were removed.

This measures assembly mechanics with synthetic data. Component behavior,
private domain adoption, production deployment and release publication
remain separate. A downstream baseline and candidate comparison identified
two existing strict-validation differences. Resolve them with the consumer
before changing its selected release. Keep the private evidence there.
