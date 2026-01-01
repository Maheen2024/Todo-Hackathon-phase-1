# Tasks: In-Memory Todo Console App

**Input**: Design documents from `/specs/001-in-memory-todo/`
**Prerequisites**: plan.md, spec.md, data-model.md, contracts/cli-contracts.md
**Language**: Python 3.11+ (stdlib only)

**Tests**: Phase I includes unit tests for models and operations

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- Paths shown below assume single project structure from plan.md

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [x] T001 Create directory structure per plan: `src/models/`, `src/store/`, `src/operations/`, `src/cli/`, `tests/unit/`, `tests/integration/`
- [x] T002 Create `src/__init__.py` package files for all src directories
- [x] T003 Create `tests/__init__.py` and `tests/unit/__init__.py`, `tests/integration/__init__.py`
- [x] T004 Create `requirements.txt` with Python 3.11+ requirement (no external dependencies for Phase I)

**Checkpoint**: Project structure ready for implementation

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**CRITICAL**: No user story work can begin until this phase is complete

### Data Model Layer

- [x] T005 [P] [FOUNDATION] Create Task class in `src/models/task.py` with id, title, description, is_complete fields
- [x] T006 [P] [FOUNDATION] Add Task.__init__() with validation for non-empty title
- [x] T007 [P] [FOUNDATION] Add Task.__repr__() for debugging
- [x] T008 [P] [FOUNDATION] Add Task.to_dict() method for serialization

### Store Layer

- [x] T009 [FOUNDATION] Create TaskStore class in `src/store/task_store.py`
- [x] T010 [FOUNDATION] Implement TaskStore._next_id counter (starts at 1)
- [x] T011 [FOUNDATION] Implement TaskStore.add_task(title, description) -> Task
- [x] T012 [FOUNDATION] Implement TaskStore.get_task(task_id) -> Optional[Task]
- [x] T013 [FOUNDATION] Implement TaskStore.get_all_tasks() -> List[Task]
- [x] T014 [FOUNDATION] Implement TaskStore.update_task(task_id, title, description) -> bool
- [x] T015 [FOUNDATION] Implement TaskStore.delete_task(task_id) -> bool
- [x] T016 [FOUNDATION] Implement TaskStore.mark_complete(task_id) -> bool
- [x] T017 [FOUNDATION] Implement TaskStore.mark_incomplete(task_id) -> bool

**Checkpoint**: Foundation ready - Task model and store complete

---

## Phase 3: User Story 1 - Add New Task (Priority: P1) 🎯 MVP

**Goal**: Users can create new tasks with title and optional description

**Independent Test**: Create a task and verify it appears in the task list with correct ID, title, description, and incomplete status

### Tests for User Story 1

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [x] T018 [P] [US1] Unit test for Task model in `tests/unit/test_task.py`
- [x] T019 [P] [US1] Unit test for TaskStore.add_task in `tests/unit/test_task_store.py`

### Implementation for User Story 1

- [x] T020 [US1] Implement add_task title validation (non-empty)
- [x] T021 [US1] Implement add_task description handling (optional)
- [x] T022 [US1] Verify ID assignment and task creation

**Checkpoint**: User Story 1 fully functional - can add tasks

---

## Phase 4: User Story 2 - View All Tasks (Priority: P1) 🎯 MVP

**Goal**: Users can see all their tasks with ID, title, description, and completion status

**Independent Test**: Add multiple tasks and verify all are displayed with correct information

### Tests for User Story 2

- [x] T023 [P] [US2] Unit test for TaskStore.get_all_tasks in `tests/unit/test_task_store.py`

### Implementation for User Story 2

- [x] T024 [US2] Implement get_all_tasks() returning tasks in ID order
- [x] T025 [US2] Handle empty collection state (return empty list)

**Checkpoint**: User Story 2 fully functional - can view all tasks

---

## Phase 5: User Story 3 - Update Task (Priority: P2)

**Goal**: Users can modify existing task's title and description

**Independent Test**: Update a task's title and/or description and verify changes are reflected

### Tests for User Story 3

- [x] T026 [P] [US3] Unit test for TaskStore.update_task in `tests/unit/test_task_store.py`

### Implementation for User Story 3

- [x] T027 [US3] Implement update_task with title/description updates
- [x] T028 [US3] Preserve is_complete status during update
- [x] T029 [US3] Handle non-existent task IDs gracefully

**Checkpoint**: User Story 3 fully functional - can update tasks

---

## Phase 6: User Story 4 - Delete Task (Priority: P2)

**Goal**: Users can remove tasks from the system

**Independent Test**: Create tasks, delete one, verify it no longer appears

### Tests for User Story 4

- [x] T030 [P] [US4] Unit test for TaskStore.delete_task in `tests/unit/test_task_store.py`

### Implementation for User Story 4

- [x] T031 [US4] Implement delete_task that removes from collection
- [x] T032 [US4] Handle non-existent task IDs gracefully

**Checkpoint**: User Story 4 fully functional - can delete tasks

---

## Phase 7: User Story 5 - Mark Task Complete/Incomplete (Priority: P1) 🎯 MVP

**Goal**: Users can change task completion status

**Independent Test**: Create tasks, mark complete/incomplete, verify status changes

### Tests for User Story 5

- [x] T033 [P] [US5] Unit test for TaskStore.mark_complete in `tests/unit/test_task_store.py`
- [x] T034 [P] [US5] Unit test for TaskStore.mark_incomplete in `tests/unit/test_task_store.py`

### Implementation for User Story 5

- [x] T035 [US5] Implement mark_complete(task_id) -> bool
- [x] T036 [US5] Implement mark_incomplete(task_id) -> bool
- [x] T037 [US5] Handle non-existent task IDs gracefully

**Checkpoint**: User Story 5 fully functional - can toggle completion status

---

## Phase 8: CLI Integration

**Purpose**: Connect business logic to user interface

### CLI Tests

- [x] T038 [P] [CLI] Integration test for CLI in `tests/test_cli.py`

### CLI Implementation

- [x] T039 [CLI] Create main application loop in `src/cli/app.py`
- [x] T040 [CLI] Implement display_menu() showing options 1-7
- [x] T041 [CLI] Implement handle_add_task() calling TaskStore
- [x] T042 [CLI] Implement handle_view_tasks() displaying all tasks
- [x] T043 [CLI] Implement handle_update_task() for updates
- [x] T044 [CLI] Implement handle_delete_task() for deletion
- [x] T045 [CLI] Implement handle_mark_complete() for completion
- [x] T046 [CLI] Implement handle_mark_incomplete() for reverting
- [x] T047 [CLI] Implement input validation for task IDs
- [x] T048 [CLI] Implement input validation for titles (non-empty)

### Entry Point

- [x] T049 [CLI] Create `src/main.py` with if __name__ == "__main__" block
- [x] T050 [CLI] Initialize TaskStore and start CLI application

---

## Phase 9: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [x] T051 [P] Run all unit tests and verify 100% pass
- [x] T052 [P] Test CLI integration manually using quickstart.md walkthrough
- [x] T053 Verify all success criteria from spec.md are met
- [x] T054 Final code cleanup and formatting

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phases 3-7)**: All depend on Foundational phase completion
  - User stories can proceed in parallel after Foundation
  - P1 stories (US1, US2, US5) form the MVP
- **CLI Integration (Phase 8)**: Depends on all user stories complete
- **Polish (Phase 9)**: Depends on all previous phases complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational - No dependencies on other stories
- **User Story 2 (P1)**: Can start after Foundational - No dependencies on other stories
- **User Story 3 (P2)**: Can start after Foundational - No dependencies on other stories
- **User Story 4 (P2)**: Can start after Foundational - No dependencies on other stories
- **User Story 5 (P1)**: Can start after Foundational - No dependencies on other stories

### Within Each User Story

- Tests MUST be written and FAIL before implementation
- Foundational tasks (models, store) before user story implementations
- Story complete before moving to CLI integration

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel
- Once Foundational phase completes, all user stories can start in parallel
- All tests for a story marked [P] can run in parallel

---

## Implementation Strategy

### MVP First (User Story 1, 2, 5 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational
3. Complete Phase 3: User Story 1 (Add Task)
4. Complete Phase 4: User Story 2 (View Tasks)
5. Complete Phase 7: User Story 5 (Mark Complete/Incomplete)
6. **STOP and VALIDATE**: Test MVP independently
7. Deploy/demo MVP if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently
3. Add User Story 2 → Test independently
4. Add User Story 5 → Test independently
5. **MVP ready at this point**
6. Add User Story 3 → Test independently
7. Add User Story 4 → Test independently
8. Add CLI Integration → Test end-to-end
9. Polish and final validation

---

## Notes

- **[P]** tasks = different files, no dependencies
- **[Story]** label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Verify tests fail before implementing
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence
