import pytest

from src.lib.errors import (
    AlreadyCompleteError,
    EmptyDescriptionError,
    InvalidIdError,
    UnknownIdError,
)
from src.services.todo_store import TodoStore


def test_add_empty_description_raises(empty_store: TodoStore) -> None:
    with pytest.raises(EmptyDescriptionError) as exc:
        empty_store.add("   ")
    assert str(exc.value) == "Description must not be empty."


def test_update_unknown_id_raises(empty_store: TodoStore) -> None:
    with pytest.raises(UnknownIdError) as exc:
        empty_store.update(999, "New")
    assert str(exc.value) == "Todo 999 was not found."


def test_update_empty_description_raises(empty_store: TodoStore) -> None:
    todo = empty_store.add("Old")
    with pytest.raises(EmptyDescriptionError) as exc:
        empty_store.update(todo.id, " ")
    assert str(exc.value) == "Description must not be empty."


def test_complete_unknown_id_raises(empty_store: TodoStore) -> None:
    with pytest.raises(UnknownIdError) as exc:
        empty_store.complete(999)
    assert str(exc.value) == "Todo 999 was not found."


def test_complete_already_complete_raises(empty_store: TodoStore) -> None:
    todo = empty_store.add("Task")
    empty_store.complete(todo.id)
    with pytest.raises(AlreadyCompleteError) as exc:
        empty_store.complete(todo.id)
    assert str(exc.value) == "Todo 1 is already complete."


@pytest.mark.parametrize("bad_id", [0, -1])
def test_invalid_id_non_positive_raises(empty_store: TodoStore, bad_id: int) -> None:
    with pytest.raises(InvalidIdError) as exc:
        empty_store.delete(bad_id)
    assert str(exc.value) == "ID must be a positive integer."
