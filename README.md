# TODO CLI Application

A simple command-line TODO application built with Python. This app allows you to manage your tasks using an in-memory storage system.

## Features

- **Add tasks**: Create new TODO items with descriptions
- **List tasks**: View all your TODO items with their status
- **Update tasks**: Modify task descriptions
- **Complete tasks**: Mark tasks as completed
- **Delete tasks**: Remove tasks from your list
- **In-memory storage**: All data is stored in memory (resets when app closes)

## Requirements

- Python 3.13+
- uv (for package management)

## Installation

1. Clone the repository
2. Install dependencies:
   ```bash
   uv sync
   ```

3. Install the package in editable mode:
   ```bash
   uv pip install -e .
   ```

## Usage

### Running the application

You can run the TODO CLI in two ways:

**Option 1: Using the `todo` command**
```bash
uv run todo
```

**Option 2: Using Python module**
```bash
python -m src.cli.main
```

### Available Commands

Once the application is running, you can use the following commands:

- `add <description>` - Add a new todo
  ```
  > add Buy groceries
  Added todo 1.
  ```

- `list` - List all todos
  ```
  > list
  Todos:
  1 [ ] Buy groceries
  2 [x] Complete project
  ```

- `update <id> <description>` - Update a todo's description
  ```
  > update 1 Buy groceries and cook dinner
  Updated todo 1.
  ```

- `complete <id>` - Mark a todo as complete
  ```
  > complete 1
  Completed todo 1.
  ```

- `delete <id>` - Delete a todo
  ```
  > delete 1
  Deleted todo 1.
  ```

- `help` - Show help message
  ```
  > help
  Commands:
    add <description>        Add a new todo
    list                     List todos
    update <id> <description> Update a todo's description
    complete <id>            Mark a todo complete
    delete <id>              Delete a todo
    help                     Show this help
    exit                     Exit the program
  ```

- `exit` - Exit the application
  ```
  > exit
  Goodbye.
  ```

## Project Structure

```
h2_phase1/
├── src/
│   ├── cli/
│   │   ├── __init__.py
│   │   ├── app.py          # Main application loop
│   │   ├── commands.py     # Command parsing and execution
│   │   ├── main.py         # Entry point for CLI
│   │   └── renderer.py     # Output rendering
│   ├── models/
│   │   ├── __init__.py
│   │   └── todo.py         # Todo data model
│   ├── services/
│   │   ├── __init__.py
│   │   └── todo_store.py   # In-memory storage
│   └── lib/
│       ├── __init__.py
│       └── errors.py       # Custom error classes
├── tests/                  # Test files
├── pyproject.toml          # Project configuration
└── README.md              # This file
```

## Error Handling

The application includes robust error handling for:
- Invalid IDs (non-numeric or non-positive)
- Unknown IDs (todo doesn't exist)
- Empty descriptions
- Attempting to complete already-completed todos
- Unknown commands

All errors are displayed with clear error messages without crashing the application.

## Development

### Running tests

```bash
uv run pytest
```

### Code formatting

```bash
uv run black src/ tests/
uv run ruff check src/ tests/
```

## Notes

- All data is stored in-memory and will be lost when the application exits
- Todo IDs are auto-incremented starting from 1
- Deleted IDs are not reused
- The application uses Python's standard library only (no external runtime dependencies)
