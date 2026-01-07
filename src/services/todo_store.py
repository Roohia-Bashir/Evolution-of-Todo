from __future__ import annotations

from dataclasses import replace

from src.lib.errors import (
    AlreadyCompleteError,
    EmptyDescriptionError,
    InvalidIdError,
    UnknownIdError,
)
from src.models.todo import Todo


class TodoStore:
    """In-memory store for todos.

    ID strategy: monotonically increasing integers starting at 1 for each program run
    (specs/001-todo-cli/research.md).

    Invariants:
    - Invalid operations never mutate state.
    - Deleted IDs are not reused.
    """

    def __init__(self) -> None:
        self._todos: dict[int, Todo] = {}
        self._next_id: int = 1

    def add(self, description: str) -> Todo:
        desc = description.strip()
        if not desc:
            raise EmptyDescriptionError("Description must not be empty.")

        todo_id = self._next_id
        todo = Todo(id=todo_id, description=desc, completed=False)
        # Mutate only after validation passes.
        self._todos[todo_id] = todo
        self._next_id += 1
        return todo

    def list(self) -> list[Todo]:
        # Stable order: by increasing ID.
        return [self._todos[todo_id] for todo_id in sorted(self._todos)]

    def update(self, todo_id: int, new_description: str) -> Todo:
        todo = self._get_existing(todo_id)

        desc = new_description.strip()
        if not desc:
            raise EmptyDescriptionError("Description must not be empty.")

        updated = replace(todo, description=desc)
        self._todos[todo_id] = updated
        return updated

    def complete(self, todo_id: int) -> Todo:
        todo = self._get_existing(todo_id)
        if todo.completed:
            raise AlreadyCompleteError(f"Todo {todo_id} is already complete.")

        updated = replace(todo, completed=True)
        self._todos[todo_id] = updated
        return updated

    def delete(self, todo_id: int) -> Todo:
        todo = self._get_existing(todo_id)
        # Remove only after validation passes.
        del self._todos[todo_id]
        return todo

    def _get_existing(self, todo_id: int) -> Todo:
        if not isinstance(todo_id, int):
            raise InvalidIdError("ID must be an integer.")
        if todo_id <= 0:
            raise InvalidIdError("ID must be a positive integer.")

        try:
            return self._todos[todo_id]
        except KeyError as exc:
            raise UnknownIdError(f"Todo {todo_id} was not found.") from exc
