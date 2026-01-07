# Data Model: Phase I – In-Memory Console Todo App

**Branch**: `001-todo-cli`
**Date**: 2026-01-06

## Entity: Todo

### Fields

- **id**: integer (unique within a single program run)
- **description**: string (user-provided text)
- **completed**: boolean

### Invariants

- `id` MUST be unique across all todos in the current run.
- `description` MUST be non-empty after trimming whitespace.

### State Transitions

- Create: (no todo) → todo exists with `completed = false`
- Complete: `completed = false` → `completed = true`
  - Completing an already-complete todo is an invalid operation (handled gracefully).
- Update: description changes, `id` and `completed` unchanged.
- Delete: todo removed; ID is not reused.

## Validation Rules

- ID input from the user MUST be a valid integer ID for update/complete/delete operations.
- Empty/whitespace-only descriptions MUST be rejected with a clear error message.
