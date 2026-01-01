# CLI Interface Contracts

**Date**: 2025-12-30
**Feature**: 001-in-memory-todo

## Menu Structure

The CLI presents a menu with the following options:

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

## Operation Contracts

### Contract: Add Task

**Input**: User selects menu option 1

**User Prompts**:
```
Enter task title: [user input]
Enter task description (optional): [user input]
```

**Success Output**:
```
Task created successfully! (ID: 1)
```

**Error Outputs**:
```
Error: Title cannot be empty. Please try again.
```

---

### Contract: View All Tasks

**Input**: User selects menu option 2

**Display Format**:
```
=== Tasks (2 total) ===

[ ] 1. Buy groceries
    Milk, eggs, bread

[x] 2. Complete project proposal
    Final review and submission

--- End of tasks ---
```

**Empty State**:
```
No tasks available. Add a task to get started!
```

---

### Contract: Update Task

**Input**: User selects menu option 3

**User Prompts**:
```
Enter task ID to update: [user input]
Enter new title (leave empty to keep current): [user input]
Enter new description (leave empty to keep current): [user input]
```

**Success Output**:
```
Task 1 updated successfully.
```

**Error Outputs**:
```
Error: Task with ID 5 not found.
Error: Title cannot be empty.
```

---

### Contract: Delete Task

**Input**: User selects menu option 4

**User Prompts**:
```
Enter task ID to delete: [user input]
```

**Success Output**:
```
Task 1 deleted successfully.
```

**Error Outputs**:
```
Error: Task with ID 5 not found.
```

---

### Contract: Mark Task Complete

**Input**: User selects menu option 5

**User Prompts**:
```
Enter task ID to mark complete: [user input]
```

**Success Output**:
```
Task 1 marked as complete.
```

**Error Outputs**:
```
Error: Task with ID 5 not found.
```

---

### Contract: Mark Task Incomplete

**Input**: User selects menu option 6

**User Prompts**:
```
Enter task ID to mark incomplete: [user input]
```

**Success Output**:
```
Task 1 marked as incomplete.
```

**Error Outputs**:
```
Error: Task with ID 5 not found.
```

---

### Contract: Exit

**Input**: User selects menu option 7

**Output**:
```
Goodbye!
```

**Effect**: Application terminates

## Input Validation Rules

| Field | Rule | Example Error |
|-------|------|---------------|
| Task ID | Must be positive integer | "Please enter a valid task ID." |
| Task ID | Must exist in collection | "Task with ID X not found." |
| Title | Cannot be empty/whitespace | "Title cannot be empty." |
| Menu Choice | Must be 1-7 | "Invalid choice. Please enter 1-7." |

## Operations Layer Interface

The CLI interacts with the Task Operations Layer through the following interface:

```python
class TaskOperations:
    def add_task(title: str, description: str) -> Task:
        """Creates a new task. Returns Task object."""
        pass

    def get_all_tasks() -> List[Task]:
        """Returns all tasks in ID order."""
        pass

    def update_task(task_id: int, title: str, description: str) -> bool:
        """Updates task. Returns True if successful."""
        pass

    def delete_task(task_id: int) -> bool:
        """Deletes task. Returns True if successful."""
        pass

    def mark_complete(task_id: int) -> bool:
        """Marks task complete. Returns True if successful."""
        pass

    def mark_incomplete(task_id: int) -> bool:
        """Marks task incomplete. Returns True if successful."""
        pass

    def get_task(task_id: int) -> Optional[Task]:
        """Returns task by ID or None if not found."""
        pass
```
