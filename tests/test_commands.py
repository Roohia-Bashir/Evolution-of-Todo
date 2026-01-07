from src.cli.commands import execute_line
from src.services.todo_store import TodoStore


def test_help_returns_help_text(empty_store: TodoStore, capsys) -> None:
    result = execute_line(empty_store, "help")
    captured = capsys.readouterr()
    assert "Commands:" in captured.out
    assert result.should_exit is False


def test_exit_sets_should_exit_true(empty_store: TodoStore, capsys) -> None:
    result = execute_line(empty_store, "exit")
    captured = capsys.readouterr()
    assert "Goodbye" in captured.out
    assert result.should_exit is True


def test_add_and_list_flow(empty_store: TodoStore, capsys) -> None:
    execute_line(empty_store, "add Buy milk")
    captured = capsys.readouterr()
    assert "Added todo 1" in captured.out

    execute_line(empty_store, "list")
    captured = capsys.readouterr()
    assert "Buy milk" in captured.out


def test_update_complete_delete_flow(empty_store: TodoStore, capsys) -> None:
    execute_line(empty_store, "add Buy milk")
    capsys.readouterr()

    execute_line(empty_store, "update 1 Buy oat milk")
    captured = capsys.readouterr()
    assert "Updated todo 1" in captured.out

    execute_line(empty_store, "complete 1")
    captured = capsys.readouterr()
    assert "Completed todo 1" in captured.out

    execute_line(empty_store, "delete 1")
    captured = capsys.readouterr()
    assert "Deleted todo 1" in captured.out

    execute_line(empty_store, "list")
    captured = capsys.readouterr()
    assert "No todos" in captured.out


def test_empty_input_returns_empty_output(empty_store: TodoStore, capsys) -> None:
    result = execute_line(empty_store, "   ")
    captured = capsys.readouterr()
    assert captured.out == ""
    assert result.should_exit is False
