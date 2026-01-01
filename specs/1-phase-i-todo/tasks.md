# Tasks: Phase I In-Memory Todo Application

**Input**: Design documents from `/specs/1-phase-i-todo/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2)
- Include exact file paths in descriptions

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [x] T001 Initialize Python project with UV in repository root
- [x] T002 Create project directory structure `src/models`, `src/services`, `src/cli` per plan.md
- [x] T003 [P] Configure `.gitignore` for Python 3.13+ projects

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

- [x] T004 Create `Task` data model in `src/models/task.py`
- [x] T005 Initialize `TodoService` with in-memory dictionary store in `src/services/todo.py`
- [x] T006 [P] Implement base error handling classes in `src/services/exceptions.py`
- [x] T007 Create application entry point `src/app.py` for component wiring

**Checkpoint**: Foundation ready - user story implementation can now begin

---

## Phase 3: User Story 1 - Task Management Basics (Priority: P1) 🎯 MVP

**Goal**: Implement core CRUD actions (Add, View, Complete) to deliver a viable MVP.

**Independent Test**: Add "Test Task", list tasks, and complete it via ID in the console.

### Implementation for User Story 1

- [x] T008 [US1] Implement `add_task` method in `src/services/todo.py`
- [x] T009 [US1] Implement `get_all_tasks` method in `src/services/todo.py`
- [x] T010 [US1] Implement `complete_task` method in `src/services/todo.py`
- [x] T011 [US1] Create basic CLI menu with Add, View, Complete options in `src/cli/menu.py`
- [x] T012 [US1] Wire CLI menu to `TodoService` in `src/app.py`
- [x] T013 [US1] Add input validation for task names in `src/services/todo.py`

**Checkpoint**: At this point, User Story 1 is fully functional and testable independently.

---

## Phase 4: User Story 2 - Task Maintenance (Priority: P2)

**Goal**: Implement maintenance actions (Update, Delete) to allow list refinement.

**Independent Test**: Update a task name and delete a task via ID, verifying changes in the list.

### Implementation for User Story 2

- [x] T014 [US2] Implement `update_task` method in `src/services/todo.py`
- [x] T015 [US2] Implement `delete_task` method in `src/services/todo.py`
- [x] T016 [US2] Add Update and Delete options to the CLI menu in `src/cli/menu.py`
- [x] T017 [US2] Implement task ID existence checks in `src/services/todo.py`

**Checkpoint**: At this point, User Stories 1 AND 2 work independently and as a whole system.

---

## Phase 5: Polish & Cross-Cutting Concerns

**Purpose**: Finalizing the application for end-users.

- [x] T018 Add exit option to CLI and handle graceful termination in `src/cli/menu.py`
- [x] T019 Implement formatted console output for task lists (e.g., table structure) in `src/cli/menu.py`
- [x] T020 [P] Documentation updates (README.md) explaining how to run with UV
- [x] T021 Manual verification against all acceptance scenarios in `spec.md`

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies.
- **Foundational (Phase 2)**: Depends on Setup (Phase 1).
- **User Story 1 (Phase 3)**: Depends on Foundational (Phase 2).
- **User Story 2 (Phase 4)**: Depends on US1 completion (Phase 3).
- **Polish (Phase 5)**: Depends on all user stories.

### Parallel Opportunities

- T003 and T002 can run in parallel.
- T006 can run in parallel with T004/T005.
- Once the service signatures are defined, CLI prototyping (T011) can theoretically start in parallel with service implementation (T008-T010) if using mocks.

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1 & 2.
2. Complete Phase 3 (US1).
3. **STOP and VALIDATE**: Test User Story 1 (Add, View, Complete).

### Incremental Delivery

1. Foundation → US1 (MVP) → US2 (Full CLI App).
