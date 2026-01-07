from __future__ import annotations

from src.cli import menu, renderer
from src.lib.errors import (
    AlreadyCompleteError,
    EmptyDescriptionError,
    InvalidIdError,
    UnknownIdError,
)
from src.services.todo_store import TodoStore


def run() -> int:
    """Run the interactive todo CLI application."""
    store = TodoStore()

    # Display welcome message
    renderer.render_welcome()

    while True:
        try:
            # Show main menu and get user's choice
            action = menu.show_main_menu()

            if action == "exit":
                renderer.render_goodbye()
                return 0

            elif action == "help":
                print(renderer.render_help())

            elif action == "list":
                renderer.render_list(store.list())

            elif action == "add":
                description = menu.prompt_for_description("add")
                if description:
                    try:
                        todo = store.add(description)
                        renderer.render_added(todo)
                    except EmptyDescriptionError as e:
                        renderer.render_error(str(e))
                else:
                    renderer.render_error("Operation cancelled.")

            elif action == "update":
                todos = store.list()
                if not todos:
                    renderer.render_error("No todos available to update.")
                    continue

                todo_id_str = menu.select_todo_from_list(store, "update")
                if todo_id_str:
                    description = menu.prompt_for_description("update")
                    if description:
                        try:
                            todo_id = int(todo_id_str)
                            todo = store.update(todo_id, description)
                            renderer.render_updated(todo)
                        except (InvalidIdError, UnknownIdError, EmptyDescriptionError) as e:
                            renderer.render_error(str(e))
                    else:
                        renderer.render_error("Operation cancelled.")
                else:
                    renderer.render_error("Operation cancelled.")

            elif action == "complete":
                todos = store.list()
                if not todos:
                    renderer.render_error("No todos available to complete.")
                    continue

                todo_id_str = menu.select_todo_from_list(store, "complete")
                if todo_id_str:
                    try:
                        todo_id = int(todo_id_str)
                        todo = store.complete(todo_id)
                        renderer.render_completed(todo)
                    except (InvalidIdError, UnknownIdError, AlreadyCompleteError) as e:
                        renderer.render_error(str(e))
                else:
                    renderer.render_error("Operation cancelled.")

            elif action == "delete":
                todos = store.list()
                if not todos:
                    renderer.render_error("No todos available to delete.")
                    continue

                todo_id_str = menu.select_todo_from_list(store, "delete")
                if todo_id_str:
                    if menu.confirm_action("Are you sure you want to delete this todo?"):
                        try:
                            todo_id = int(todo_id_str)
                            todo = store.delete(todo_id)
                            renderer.render_deleted(todo)
                        except (InvalidIdError, UnknownIdError) as e:
                            renderer.render_error(str(e))
                    else:
                        renderer.render_error("Deletion cancelled.")
                else:
                    renderer.render_error("Operation cancelled.")

        except KeyboardInterrupt:
            # Handle Ctrl+C gracefully
            print("\n")
            renderer.render_goodbye()
            return 0
        except EOFError:
            # Handle Ctrl+D gracefully
            print("\n")
            renderer.render_goodbye()
            return 0


def main() -> int:
    return run()
