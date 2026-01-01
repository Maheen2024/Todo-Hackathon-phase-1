# Todo Application

A command-line todo application that manages tasks entirely in memory.

## Features

- Add new tasks with title and description
- View all tasks with their status
- Update existing tasks
- Delete tasks
- Mark tasks as complete/incomplete
- Interactive menu-driven interface

## Requirements

- Python 3.11 or higher

## Installation

1. Clone or download this repository
2. Navigate to the project directory

## Usage

Run the application:
```bash
python src/main.py
```

The application will display a menu with the following options:
```
=== Todo Application ===
1. Add Task
2. View All Tasks
3. Update Task
4. Delete Task
5. Mark Task Complete
6. Mark Task Incomplete
7. Exit

Enter your choice (1-7):
```

## Testing

Run the unit tests:
```bash
python -m pytest tests/
```

All 28 tests should pass.

## Project Structure

```
src/
├── models/
│   └── task.py          # Task entity
├── store/
│   └── task_store.py    # In-memory store
├── cli/
│   └── app.py           # CLI interface
└── main.py              # Entry point
tests/
├── unit/
│   ├── test_task.py     # Task unit tests
│   └── test_task_store.py # Store unit tests
```

## Architecture

- **Task Model**: Represents a single todo item with id, title, description, and completion status
- **Task Store**: In-memory collection management with CRUD operations
- **CLI Interface**: Interactive menu-driven user interface
- **Main Entry Point**: Application initialization

## Notes

- All data is stored in memory only and will be lost when the application exits
- No external dependencies required
- Built with clean Python code following separation of concerns