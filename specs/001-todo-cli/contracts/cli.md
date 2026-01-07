# CLI Contracts: Phase I – In-Memory Console Todo App

**Branch**: `001-todo-cli`
**Date**: 2026-01-06

These contracts define the user-facing CLI commands at a behavioral level. They intentionally do
not specify parsing libraries or code structure.

## General

- The program MUST run as an interactive console application.
- The program MUST present available commands on startup and/or via a help command.
- All commands MUST provide clear success or error messages.

## Command: add

- **Purpose**: Create a new todo.
- **Input**: A description string.
- **Success Output**:
  - MUST confirm creation.
  - MUST communicate the created todo's ID.
- **Error Output**:
  - If description is empty/whitespace-only, MUST print an error and not create a todo.

## Command: list

- **Purpose**: View todos.
- **Input**: none.
- **Success Output**:
  - If there are no todos, MUST state that the list is empty.
  - Otherwise MUST render each todo showing: ID, completion status, description.

## Command: update

- **Purpose**: Update an existing todo's description.
- **Input**: todo ID and new description.
- **Success Output**: MUST confirm the update.
- **Error Output**:
  - Invalid ID format → MUST print an error.
  - Unknown ID → MUST print an error.
  - Empty/whitespace-only description → MUST print an error.

## Command: complete

- **Purpose**: Mark an existing todo complete.
- **Input**: todo ID.
- **Success Output**: MUST confirm completion.
- **Error Output**:
  - Invalid ID format → MUST print an error.
  - Unknown ID → MUST print an error.
  - Already complete → MUST print an error or an informative message that no change was made.

## Command: delete

- **Purpose**: Delete an existing todo.
- **Input**: todo ID.
- **Success Output**: MUST confirm deletion.
- **Error Output**:
  - Invalid ID format → MUST print an error.
  - Unknown ID → MUST print an error.

## Command: exit

- **Purpose**: End the program.
- **Input**: none.
- **Output**: MAY print a short goodbye/confirmation.
