from src.cli.commands import execute_line
from src.services.todo_store import TodoStore


def test_add_empty_description_renders_error(empty_store: TodoStore, capsys) -> None:
    execute_line(empty_store, "add")
    captured = capsys.readouterr()
    assert "Error: Description must not be empty." in captured.out


def test_unknown_command_renders_error(empty_store: TodoStore, capsys) -> None:
    execute_line(empty_store, "bogus")
    captured = capsys.readouterr()
    assert "Error: Unknown command: bogus" in captured.out


def test_invalid_id_format_renders_error(empty_store: TodoStore, capsys) -> None:
    execute_line(empty_store, "complete foo")
    captured = capsys.readouterr()
    assert "Error: ID must be a positive integer." in captured.out


def test_update_missing_description_renders_error(empty_store: TodoStore, capsys) -> None:
    execute_line(empty_store, "update 1")
    captured = capsys.readouterr()
    assert "Error: Expected an ID and a description." in captured.out


def test_complete_already_complete_renders_error(empty_store: TodoStore, capsys) -> None:
    execute_line(empty_store, "add Task")
    execute_line(empty_store, "complete 1")
    capsys.readouterr()

    execute_line(empty_store, "complete 1")
    captured = capsys.readouterr()
    assert "Error: Todo 1 is already complete." in captured.out
