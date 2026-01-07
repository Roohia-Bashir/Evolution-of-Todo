from __future__ import annotations

from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.text import Text

from src.models.todo import Todo

console = Console()


def render_welcome() -> None:
    """Display a beautiful welcome message."""
    welcome_text = Text()
    welcome_text.append("📝 ", style="bold yellow")
    welcome_text.append("Welcome to Todo CLI", style="bold cyan")
    welcome_text.append(" ✨", style="bold yellow")

    panel = Panel(
        welcome_text,
        border_style="cyan",
        padding=(1, 2),
    )
    console.print(panel)


def render_help() -> str:
    return (
        "Commands:\n"
        "  add <description>        Add a new todo\n"
        "  list                     List todos\n"
        "  update <id> <description> Update a todo's description\n"
        "  complete <id>            Mark a todo complete\n"
        "  delete <id>              Delete a todo\n"
        "  help                     Show this help\n"
        "  exit                     Exit the program\n"
    )


def render_added(todo: Todo) -> None:
    """Display success message when todo is added."""
    console.print(f"✅ [green]Added todo {todo.id}:[/green] [white]{todo.description}[/white]")


def render_updated(todo: Todo) -> None:
    """Display success message when todo is updated."""
    console.print(f"📝 [blue]Updated todo {todo.id}:[/blue] [white]{todo.description}[/white]")


def render_completed(todo: Todo) -> None:
    """Display success message when todo is completed."""
    console.print(f"🎉 [green bold]Completed todo {todo.id}![/green bold] [dim]{todo.description}[/dim]")


def render_deleted(todo: Todo) -> None:
    """Display success message when todo is deleted."""
    console.print(f"🗑️  [red]Deleted todo {todo.id}:[/red] [dim]{todo.description}[/dim]")


def render_error(message: str) -> None:
    """Display error message."""
    console.print(f"❌ [red bold]Error:[/red bold] [yellow]{message}[/yellow]")


def render_list(todos: list[Todo]) -> None:
    """Display todos in a beautiful table."""
    if not todos:
        console.print(Panel(
            "[yellow]📭 No todos yet! Add one to get started.[/yellow]",
            border_style="yellow",
            padding=(1, 2),
        ))
        return

    table = Table(
        title="📋 Your Todos",
        title_style="bold cyan",
        border_style="cyan",
        header_style="bold magenta",
        show_lines=True,
    )

    table.add_column("ID", style="cyan", justify="center", width=6)
    table.add_column("Status", justify="center", width=10)
    table.add_column("Description", style="white")

    for todo in todos:
        if todo.completed:
            status = "✅ Done"
            status_style = "green"
            desc_style = "dim"
        else:
            status = "⏳ Pending"
            status_style = "yellow"
            desc_style = "white"

        table.add_row(
            str(todo.id),
            f"[{status_style}]{status}[/{status_style}]",
            f"[{desc_style}]{todo.description}[/{desc_style}]",
        )

    console.print(table)


def render_goodbye() -> None:
    """Display goodbye message."""
    goodbye_text = Text()
    goodbye_text.append("👋 ", style="bold yellow")
    goodbye_text.append("Goodbye! Have a productive day!", style="bold green")
    goodbye_text.append(" ✨", style="bold yellow")

    console.print(Panel(
        goodbye_text,
        border_style="green",
        padding=(1, 2),
    ))


def render_menu_prompt() -> None:
    """Display the menu prompt."""
    console.print("\n[bold cyan]What would you like to do?[/bold cyan]")
