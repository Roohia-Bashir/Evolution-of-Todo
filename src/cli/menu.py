from __future__ import annotations

import questionary
from questionary import Style

from src.services.todo_store import TodoStore

# Custom style with beautiful colors
custom_style = Style(
    [
        ("qmark", "fg:#e5c07b bold"),  # Question mark - gold
        ("question", "fg:#61afef bold"),  # Question text - blue
        ("answer", "fg:#98c379 bold"),  # Answer - green
        ("pointer", "fg:#e06c75 bold"),  # Arrow pointer - red
        ("highlighted", "fg:#61afef bold"),  # Selected option - blue
        ("selected", "fg:#98c379"),  # After selection - green
        ("separator", "fg:#56b6c2"),  # Separator - cyan
        ("instruction", "fg:#abb2bf"),  # Instructions - light gray
        ("text", "fg:#e5e5e5"),  # Default text - white
        ("disabled", "fg:#666666 italic"),  # Disabled - dark gray
    ]
)


def show_main_menu() -> str:
    """Display the main menu with arrow key navigation."""
    choices = [
        {"name": "➕ Add a new todo", "value": "add"},
        {"name": "📋 List all todos", "value": "list"},
        {"name": "✏️  Update a todo", "value": "update"},
        {"name": "✅ Mark todo as complete", "value": "complete"},
        {"name": "🗑️  Delete a todo", "value": "delete"},
        {"name": "❓ Help", "value": "help"},
        {"name": "👋 Exit", "value": "exit"},
    ]

    answer = questionary.select(
        "What would you like to do?",
        choices=choices,
        style=custom_style,
        use_shortcuts=True,
        use_arrow_keys=True,
        use_jk_keys=True,
    ).ask()

    return answer if answer else "exit"


def prompt_for_description(action: str = "add") -> str | None:
    """Prompt user for a todo description."""
    if action == "add":
        prompt_text = "Enter todo description:"
        emoji = "✍️"
    else:
        prompt_text = "Enter new description:"
        emoji = "✍️"

    answer = questionary.text(
        f"{emoji} {prompt_text}",
        style=custom_style,
    ).ask()

    return answer


def prompt_for_id(action: str) -> str | None:
    """Prompt user for a todo ID."""
    action_emojis = {
        "update": "✏️",
        "complete": "✅",
        "delete": "🗑️",
    }

    emoji = action_emojis.get(action, "🔢")

    answer = questionary.text(
        f"{emoji} Enter todo ID:",
        style=custom_style,
    ).ask()

    return answer


def select_todo_from_list(store: TodoStore, action: str) -> str | None:
    """Let user select a todo from a list using arrow keys."""
    todos = store.list()

    if not todos:
        return None

    action_labels = {
        "update": "Select todo to update:",
        "complete": "Select todo to complete:",
        "delete": "Select todo to delete:",
    }

    choices = []
    for todo in todos:
        status = "✅" if todo.completed else "⏳"
        label = f"{status} [{todo.id}] {todo.description}"
        choices.append({"name": label, "value": str(todo.id)})

    answer = questionary.select(
        action_labels.get(action, "Select a todo:"),
        choices=choices,
        style=custom_style,
        use_shortcuts=True,
        use_arrow_keys=True,
        use_jk_keys=True,
    ).ask()

    return answer


def confirm_action(message: str) -> bool:
    """Ask for confirmation."""
    answer = questionary.confirm(message, style=custom_style, default=False).ask()
    return answer if answer is not None else False
