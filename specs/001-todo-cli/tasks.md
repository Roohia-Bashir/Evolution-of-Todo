---

description: "Tasks for Phase I – In-Memory Console Todo App"
---

# Tasks: Phase I – In-Memory Console Todo App

**Input**: Design documents from `/specs/001-todo-cli/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/, quickstart.md

**Tests**: Minimal unit tests are required (pytest) per spec.md update (see "Testing (In Scope)").

> **NOTE: Write test assertions first for new behavior, then implement/fix until tests pass.**

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/` at repository root

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [x] T001 Initialize uv project config in pyproject.toml and .python-version (Python >=3.13)
- [x] T002 Create source tree per plan in src/models/, src/services/, src/cli/, src/lib/
- [x] T003 Create module stubs: src/models/todo.py, src/services/todo_store.py, src/cli/app.py, src/cli/commands.py, src/cli/renderer.py, src/lib/errors.py
- [x] T004 Capture CLI behavioral contract by ensuring specs/001-todo-cli/contracts/cli.md matches spec.md and plan decisions
- [x] T005 Add entrypoint wiring in src/cli/app.py so running the program starts the interactive loop (no persistence)
- [x] T005A Add dev tooling dependencies (black, ruff, pytest) and generate uv.lock in pyproject.toml and uv.lock
- [x] T005B Create tests/ directory and minimal pytest suite in tests/ (no external services)
- [x] T005C Add ruff configuration to pyproject.toml (or ruff.toml) aligned with PEP 8
- [x] T005D Add black configuration to pyproject.toml (line length + target version)
- [x] T005E Run ruff + black + pytest locally and fix any failures

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [x] T006 Define Todo entity in src/models/todo.py (id, description, completed) per specs/001-todo-cli/data-model.md
- [x] T007 Define domain/validation error types in src/lib/errors.py for invalid ID, unknown ID, empty description
- [x] T008 Implement in-memory TodoStore skeleton in src/services/todo_store.py with internal storage and ID generation strategy (monotonically increasing ints)
- [x] T009 Implement renderer skeleton in src/cli/renderer.py for consistent success/error messages and todo listing format
- [x] T010 Implement command parsing/dispatch skeleton in src/cli/commands.py (command verb + args; error handling; help text)

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Create and view todos (Priority: P1) 🎯 MVP

**Goal**: User can add todos and list them during a single run

**Independent Test**: Follow "Verify User Story 1" in specs/001-todo-cli/quickstart.md

### Implementation for User Story 1

- [x] T011 [US1] Implement TodoStore.add(description) in src/services/todo_store.py (validate non-empty; return created Todo)
- [x] T012 [US1] Implement TodoStore.list() in src/services/todo_store.py (return todos in stable order)
- [x] T013 [US1] Implement CLI command handler for "add" in src/cli/commands.py (parse description; call store; render success/error)
- [x] T014 [US1] Implement CLI command handler for "list" in src/cli/commands.py (call store; render empty vs list)
- [x] T015 [US1] Implement renderer outputs for add/list in src/cli/renderer.py (stable, human-readable)
- [x] T016 [US1] Wire command loop in src/cli/app.py for commands: add, list, help, exit (loop continues on errors)

**Checkpoint**: User Story 1 is fully functional and manually verifiable (MVP)

---

## Phase 4: User Story 2 - Update and complete todos (Priority: P2)

**Goal**: User can update descriptions and mark todos complete

**Independent Test**: Follow "Verify User Story 2" in specs/001-todo-cli/quickstart.md

### Implementation for User Story 2

- [x] T017 [US2] Implement TodoStore.update(todo_id, new_description) in src/services/todo_store.py (validate ID + description)
- [x] T018 [US2] Implement TodoStore.complete(todo_id) in src/services/todo_store.py (validate ID; reject already-complete)
- [x] T019 [US2] Implement CLI command handler for "update" in src/cli/commands.py (parse ID + description; render outcomes)
- [x] T020 [US2] Implement CLI command handler for "complete" in src/cli/commands.py (parse ID; render outcomes)
- [x] T021 [US2] Extend renderer outputs in src/cli/renderer.py for update/complete success and error paths
- [x] T022 [US2] Update help text in src/cli/commands.py to include update/complete usage

**Checkpoint**: User Stories 1 and 2 both work in a single run

---

## Phase 5: User Story 3 - Delete todos (Priority: P3)

**Goal**: User can delete todos by ID

**Independent Test**: Follow "Verify User Story 3" in specs/001-todo-cli/quickstart.md

### Implementation for User Story 3

- [x] T023 [US3] Implement TodoStore.delete(todo_id) in src/services/todo_store.py (validate ID; remove without reusing ID)
- [x] T024 [US3] Implement CLI command handler for "delete" in src/cli/commands.py (parse ID; render outcomes)
- [x] T025 [US3] Extend renderer outputs in src/cli/renderer.py for delete success and error paths
- [x] T026 [US3] Update help text in src/cli/commands.py to include delete usage

**Checkpoint**: All user stories work and remain independently verifiable via quickstart.md

---

## Phase 6: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [x] T027 Normalize and document exact listing format and message wording in specs/001-todo-cli/contracts/cli.md (align with actual behavior)
- [x] T028 Ensure all edge cases listed in specs/001-todo-cli/spec.md are handled without crashing (manual pass using quickstart.md)
- [x] T029 Run through full quickstart.md end-to-end and fix any mismatches between implementation and spec/contract

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: Depend on Foundational completion
  - Proceed in priority order (US1 → US2 → US3)
- **Polish (Phase 6)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational - no dependencies on other stories
- **User Story 2 (P2)**: Requires US1 to exist (needs an existing todo to update/complete)
- **User Story 3 (P3)**: Requires US1 to exist (needs an existing todo to delete)

### Parallel Opportunities

- [P] tasks are not included here because this Phase I feature is intentionally small and most tasks
  touch the same set of core files. Parallel work is still possible by splitting across modules
  (models vs store vs CLI), but coordination is required to avoid merge conflicts.

---

## Parallel Example: User Story 1

```text
# Can be done in parallel if coordinated (different files):
Task: "Implement TodoStore.add/list in src/services/todo_store.py"
Task: "Implement renderer outputs in src/cli/renderer.py"
Task: "Implement command handlers in src/cli/commands.py"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational
3. Complete Phase 3: User Story 1
4. Validate using specs/001-todo-cli/quickstart.md (US1)

### Incremental Delivery

1. Add US1 → validate
2. Add US2 → validate
3. Add US3 → validate
