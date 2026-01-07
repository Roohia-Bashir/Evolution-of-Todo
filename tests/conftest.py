import pytest

from src.services.todo_store import TodoStore


@pytest.fixture
def empty_store() -> TodoStore:
    return TodoStore()
