from __future__ import annotations

from dataclasses import dataclass

from src.cli import renderer
from src.lib.errors import (
    AlreadyCompleteError,
    EmptyDescriptionError,
    InvalidIdError,
    TodoError,
    UnknownCommandError,
    UnknownIdError,
)
from src.services.todo_store import TodoStore


@dataclass(frozen=True, slots=True)
class CommandResult:
    """Structured CLI result for a single command execution."""

    should_exit: bool = False


def execute_line(store: TodoStore, line: str) -> CommandResult:
    """Parse and execute one user input line.

    This function renders output directly using the renderer module.
    """

    stripped = line.strip()
    if not stripped:
        return CommandResult()

    parts = stripped.split()
    verb = parts[0].lower()
    args = parts[1:]

    try:
        if verb == "help":
            print(renderer.render_help())
            return CommandResult()
        if verb == "exit":
            renderer.render_goodbye()
            return CommandResult(should_exit=True)
        if verb == "add":
            description = " ".join(args)
            todo = store.add(description)
            renderer.render_added(todo)
            return CommandResult()
        if verb == "list":
            todos = store.list()
            renderer.render_list(todos)
            return CommandResult()
        if verb == "update":
            todo_id, description = _parse_id_and_description(args)
            todo = store.update(todo_id, description)
            renderer.render_updated(todo)
            return CommandResult()
        if verb == "complete":
            todo_id = _parse_id(args)
            todo = store.complete(todo_id)
            renderer.render_completed(todo)
            return CommandResult()
        if verb == "delete":
            todo_id = _parse_id(args)
            todo = store.delete(todo_id)
            renderer.render_deleted(todo)
            return CommandResult()

        raise UnknownCommandError(f"Unknown command: {verb}")
    except (
        InvalidIdError,
        UnknownIdError,
        EmptyDescriptionError,
        AlreadyCompleteError,
    ) as exc:
        renderer.render_error(str(exc))
        return CommandResult()
    except TodoError as exc:
        # Fallback for any other domain errors.
        renderer.render_error(str(exc))
        return CommandResult()


def _parse_id(args: list[str]) -> int:
    if len(args) != 1:
        raise InvalidIdError("Expected exactly one ID argument.")
    raw = args[0]
    try:
        todo_id = int(raw)
    except ValueError as exc:
        raise InvalidIdError("ID must be a positive integer.") from exc
    if todo_id <= 0:
        raise InvalidIdError("ID must be a positive integer.")
    return todo_id


def _parse_id_and_description(args: list[str]) -> tuple[int, str]:
    if len(args) < 2:
        raise EmptyDescriptionError("Expected an ID and a description.")
    todo_id = _parse_id([args[0]])
    description = " ".join(args[1:])
    return todo_id, description
