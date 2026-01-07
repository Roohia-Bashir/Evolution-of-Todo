from src.services.todo_store import TodoStore


def test_add_returns_todo_with_id_starting_at_1(empty_store: TodoStore) -> None:
    todo = empty_store.add("Buy milk")
    assert todo.id == 1
    assert todo.description == "Buy milk"
    assert todo.completed is False


def test_add_strips_whitespace(empty_store: TodoStore) -> None:
    todo = empty_store.add("  Buy milk  ")
    assert todo.description == "Buy milk"


def test_add_increments_id(empty_store: TodoStore) -> None:
    todo1 = empty_store.add("First")
    todo2 = empty_store.add("Second")
    assert todo1.id == 1
    assert todo2.id == 2


def test_list_returns_stable_id_order(empty_store: TodoStore) -> None:
    empty_store.add("First")
    empty_store.add("Second")
    todos = empty_store.list()
    assert [t.id for t in todos] == [1, 2]


def test_update_changes_description(empty_store: TodoStore) -> None:
    todo = empty_store.add("Old")
    updated = empty_store.update(todo.id, "New")
    assert updated.id == todo.id
    assert updated.description == "New"
    assert updated.completed is False


def test_complete_marks_completed_true(empty_store: TodoStore) -> None:
    todo = empty_store.add("Task")
    completed = empty_store.complete(todo.id)
    assert completed.completed is True


def test_delete_removes_todo(empty_store: TodoStore) -> None:
    todo = empty_store.add("Task")
    deleted = empty_store.delete(todo.id)
    assert deleted.id == todo.id
    assert empty_store.list() == []


def test_deleted_ids_are_not_reused(empty_store: TodoStore) -> None:
    todo1 = empty_store.add("One")
    empty_store.delete(todo1.id)
    todo2 = empty_store.add("Two")
    assert todo2.id == 2
