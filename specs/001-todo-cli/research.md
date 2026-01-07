# Research: Phase I – In-Memory Console Todo App

**Branch**: `001-todo-cli`
**Date**: 2026-01-06

## Decisions

### Decision: Command interpreter loop

- **What was chosen**: A simple interactive loop that reads one line of user input at a time, parses
  a command verb plus arguments, executes the corresponding operation, prints a result, and repeats
  until exit.
- **Rationale**: Deterministic behavior, minimal dependencies, and easy to manually verify.
- **Alternatives considered**:
  - argparse-style subcommands (non-interactive)
  - menu-driven prompt UI

### Decision: Todo ID strategy

- **What was chosen**: Monotonically increasing integer IDs starting at 1 for each program run.
- **Rationale**: Predictable IDs that are easy to type and reference.
- **Alternatives considered**:
  - UUIDs
  - reusing deleted IDs

### Decision: Output contract discipline

- **What was chosen**: Provide consistent, human-readable output for success and error paths, and a
  stable todo listing format showing ID, completion status, and description.
- **Rationale**: Makes behavior easy to verify and avoids silent failures.
- **Alternatives considered**:
  - free-form messages
  - JSON-only output

## Open Questions

None (spec did not introduce [NEEDS CLARIFICATION]).
