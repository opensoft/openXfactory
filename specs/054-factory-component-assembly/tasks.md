# Feature 054 tasks

## Setup

- [x] T001 [O] Record the owner's layout, scope and qualification cases (FR-01–05). — files: `specs/054-factory-component-assembly/`

## US1 · Reproduce the stack

- [x] T002 [US1] [O] Mount the reviewed xMuscle assembly with its internal consumption pin (FR-01). — files: `.gitmodules`, `components/openXmuscle`, `contracts/openxmuscle-pin.yaml`, `scripts/doc_health/pin_class.py`, `tests/doc-health/test_sentinel_vocabulary.py`, `tests/headless_profile/test_provisional_candidate.py`

## US2 · Reject inconsistent selections

- [x] T003 [US2] [O] Exercise missing, stale, foreign and nested leaf dependencies (FR-02–04). — files: `tests/component_assembly/test_components.py`
- [x] T004 [US2] [O] Verify the graph offline and in read-only CI (FR-02–04). — files: `scripts/verify-factory-components.py`, `scripts/doc_health/pin_shapes.py`, `tests/doc-health/test_pin_shape_adapter.py`, `tests/doc-health/test_tag_hygiene_pinned_targets.py`, `.github/workflows/factory-components.yml`

## US3 · Upgrade and restore

- [x] T005 [US3] [O] Document operation, human review and restoration of the first selection (FR-05). — files: `README.md`, `specs/054-factory-component-assembly/quickstart.md`
- [x] T006 [US3] [O] Add the xMesh assembly after the xMuscle check (FR-01, FR-05). — files: `.gitmodules`, `components/openXmesh`, `contracts/openxmesh-pin.yaml`, `scripts/verify-factory-components.py`, `scripts/doc_health/pin_shapes.py`, `tests/doc-health/test_pin_shape_adapter.py`, `scripts/doc_health/pin_class.py`, `tests/doc-health/test_sentinel_vocabulary.py`, `tests/headless_profile/test_provisional_candidate.py`
- [x] T007 [US3] [O] Add the xMind assembly after the xMesh check (FR-01, FR-05). — files: `.gitmodules`, `components/openXmind`, `contracts/openxmind-pin.yaml`, `scripts/verify-factory-components.py`, `scripts/doc_health/pin_shapes.py`, `tests/doc-health/test_pin_shape_adapter.py`, `scripts/doc_health/pin_class.py`, `tests/doc-health/test_sentinel_vocabulary.py`, `tests/headless_profile/test_provisional_candidate.py`

## Final verification

- [x] T008 [O] Record exact selections, regression and rollback outcomes for review. — files: `specs/054-factory-component-assembly/evidence.md`
- [ ] T009 [O] Confirm human approval, upstream integration and final hosted results before closing the handoff. — files: `openspec/changes/split-factory-components/tasks.md`

T001 precedes the first mount. T003 and T004 qualify that mount before
T005–T007. T008 precedes T009. Each admission requires its own review.
