# Quickstart: Phase I – In-Memory Console Todo App

**Branch**: `001-todo-cli`
**Date**: 2026-01-06

This quickstart is for manual verification of the feature behavior.

## Preconditions

- Start the program (new run).

## Verify User Story 1 (Create + View)

1. Add a todo with description "Buy milk".
2. List todos.
3. Confirm the list includes an item with:
   - a numeric ID
   - description "Buy milk"
   - status "incomplete" (or equivalent)

## Verify User Story 2 (Update + Complete)

1. Update the "Buy milk" todo's description to "Buy oat milk".
2. List todos and confirm the description changed.
3. Mark the todo complete.
4. List todos and confirm it is shown as complete.

## Verify User Story 3 (Delete)

1. Delete the todo by ID.
2. List todos.
3. Confirm the list is empty.

## Verify Edge Cases

- Try add with empty description → error, no todo created.
- Try update/complete/delete with non-integer ID → error, program continues.
- Try update/complete/delete with unknown ID → error, program continues.
- Try complete an already-complete todo → error/informative message, program continues.
- Restart program → list begins empty.
