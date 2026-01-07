from __future__ import annotations


class TodoError(Exception):
    """Base error for todo operations."""


class InvalidIdError(TodoError):
    """Raised when a user-provided ID is not a valid todo ID."""


class UnknownIdError(TodoError):
    """Raised when a todo ID does not exist in the current store."""


class EmptyDescriptionError(TodoError):
    """Raised when a description is empty/whitespace-only."""


class AlreadyCompleteError(TodoError):
    """Raised when attempting to complete an already-complete todo."""


class UnknownCommandError(TodoError):
    """Raised when the CLI cannot route a command verb."""
