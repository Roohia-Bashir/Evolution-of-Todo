# Implementation Plan: Phase I – In-Memory Console Todo App

**Branch**: `001-todo-cli` | **Date**: 2026-01-06 | **Spec**: `specs/001-todo-cli/spec.md`
**Input**: Feature specification from `/specs/001-todo-cli/spec.md`

## Summary

Build a single-process, console-based todo application that supports creating, viewing, updating,
completing, and deleting todos, with deterministic behavior, explicit error messages, and no
persistence between runs.

## Technical Context

**Language/Version**: Python (3.13+ required by spec; implementation environment may use a different
interpreter as long as project configuration declares the required minimum)

**Primary Dependencies**: Standard library only (no unnecessary dependencies). Environment tooling:
uv for project initialization and management.

**Storage**: In-memory only (no files, no databases)

**Testing**: pytest (minimal unit tests for store + command parsing); no external services

**Target Platform**: Local CLI execution on a developer machine (single process)

**Project Type**: Single project (application)

**Performance Goals**: Interactive CLI responsiveness for small todo lists (no explicit perf target)

**Constraints**:
- No persistence between runs
- No web frameworks
- Human-readable, consistent console output

**Scale/Scope**: Single-user, single-session todo management (Phase I)

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

- ✅ Specification-first: spec exists at `specs/001-todo-cli/spec.md`
- ✅ Deterministic behavior: required (no time/random-dependent output)
- ✅ Smallest viable change: Phase I only; no extra features beyond spec
- ✅ Phase separation: Phase I explicitly in-memory; no persistence introduced
- ✅ Clear errors/user feedback: required by spec
- ✅ Constraints enforced:
  - No databases
  - No file persistence
  - No web frameworks

Gate result: PASS (no violations identified)

## Phase 0: Outline & Research (decisions)

These are lightweight decisions to remove ambiguity before implementation:

- Decision: Use a simple command interpreter loop (read a line of user input; parse verb + args)
  - Rationale: Keeps behavior deterministic and avoids external dependencies.
  - Alternatives: argparse subcommands; interactive menu prompts.

- Decision: Use an in-memory store with monotonically increasing integer IDs
  - Rationale: Predictable, easy to reference in user commands.
  - Alternatives: UUIDs; reuse deleted IDs.

- Decision: Define a single, consistent rendering format for todo listings and messages
  - Rationale: Improves usability and makes behavior easier to verify.

Outputs for Phase 0 are recorded in `specs/001-todo-cli/research.md`.

## Project Structure

### Documentation (this feature)

```text
specs/001-todo-cli/
├── plan.md              # This file (/sp.plan command output)
├── research.md          # Phase 0 output (/sp.plan command)
├── data-model.md        # Phase 1 output (/sp.plan command)
├── quickstart.md        # Phase 1 output (/sp.plan command)
├── contracts/           # Phase 1 output (/sp.plan command)
└── tasks.md             # Phase 2 output (/sp.tasks command - NOT created by /sp.plan)
```

### Source Code (repository root)

```text
src/
├── models/
│   └── todo.py
├── services/
│   └── todo_store.py
├── cli/
│   ├── commands.py
│   ├── renderer.py
│   └── app.py
└── lib/
    └── errors.py
```

**Structure Decision**: Single-project CLI app with separation between model, store/services, CLI
parsing/dispatch, and rendering.

## Complexity Tracking

No constitution violations requiring justification.

| Violation | Why Needed | Simpler Alternative Rejected Because |
|-----------|------------|-------------------------------------|
| none | n/a | n/a |

## Phase 1: Design Artifacts

Phase 1 produces:
- `research.md`: decisions and rationale (Phase 0)
- `data-model.md`: todo entity + validation/state transitions
- `contracts/`: CLI command contracts (inputs/outputs/errors) for each user action
- `quickstart.md`: manual verification steps to exercise US1/US2/US3

Re-check Constitution Check after Phase 1: expected to remain PASS.

## Next Steps

- Generate Phase 0/1 design artifacts (research.md, data-model.md, contracts/, quickstart.md).
- Generate `tasks.md` via `/sp.tasks`.

## ADR Suggestions (optional)

📋 Architectural decision detected: Define CLI interaction model (command loop + parsing strategy) and
project module boundaries — Document reasoning and tradeoffs? Run `/sp.adr cli-architecture`.

📋 Architectural decision detected: Choose ID generation strategy for in-memory store — Document
reasoning and tradeoffs? Run `/sp.adr todo-id-strategy`.

📋 Architectural decision detected: Define canonical console output format for lists and errors —
Document reasoning and tradeoffs? Run `/sp.adr cli-output-contract`.

SUCCESS

Plan ready.

Proceed to `/sp.tasks`.
