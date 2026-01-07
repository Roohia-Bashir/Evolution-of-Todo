from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class Todo:
    """A single todo item.

    Fields are defined by specs/001-todo-cli/data-model.md.
    """

    id: int
    description: str
    completed: bool = False
