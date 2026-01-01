# Quickstart: In-Memory Todo Console App

**Date**: 2025-12-30
**Feature**: 001-in-memory-todo

## Prerequisites

- Python 3.11+ (or Rust 1.75+, Go 1.21+ - language not yet finalized)

## Installation

```bash
# Clone the repository
git clone <repository-url>
cd todo-hackathon

# Navigate to project directory
cd src/

# No external dependencies required for Phase I
```

## Running the Application

```bash
# Run the CLI application
python main.py

# Or with explicit interpreter
python3 main.py
```

## Usage Walkthrough

### Starting the Application

```text
=== Todo Application ===
1. Add Task
2. View All Tasks
3. Update Task
4. Delete Task
5. Mark Task Complete
6. Mark Task Incomplete
7. Exit

Enter your choice (1-7): _
```

### Adding a Task

```text
Enter your choice (1-7): 1
Enter task title: Buy groceries
Enter task description (optional): Milk, eggs, bread
Task created successfully! (ID: 1)
```

### Viewing Tasks

```text
Enter your choice (1-7): 2

=== Tasks (1 total) ===

[ ] 1. Buy groceries
    Milk, eggs, bread

--- End of tasks ---
```

### Marking a Task Complete

```text
Enter your choice (1-7): 5
Enter task ID to mark complete: 1
Task 1 marked as complete.
```

### Viewing Completed Task

```text
Enter your choice (1-7): 2

=== Tasks (1 total) ===

[x] 1. Buy groceries
    Milk, eggs, bread

--- End of tasks ---
```

### Exiting

```text
Enter your choice (1-7): 7
Goodbye!
```

## Testing

```bash
# Run all tests
python -m pytest tests/ -v

# Run specific test file
python -m pytest tests/test_task.py -v
```

## Architecture Overview

```
main.py          # Application entry point
    |
    v
cli/app.py       # User interface layer
    |
    v
operations/
    task_ops.py  # Business logic
    |
    v
store/
    task_store.py # In-memory state
    |
    v
models/
    task.py      # Data structures
```

## Key Commands Reference

| Action | Menu Option | Command/Input |
|--------|-------------|---------------|
| Add Task | 1 | Enter title, optionally description |
| View Tasks | 2 | Automatic display |
| Update Task | 3 | Enter ID, new title, new description |
| Delete Task | 4 | Enter ID to delete |
| Mark Complete | 5 | Enter ID to complete |
| Mark Incomplete | 6 | Enter ID to revert |
| Exit | 7 | Automatic termination |

## Notes

- All tasks are stored in memory only - they are lost when the application exits
- Task IDs are assigned sequentially (1, 2, 3...)
- Invalid inputs result in clear error messages, not crashes
