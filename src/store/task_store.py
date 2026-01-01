"""TaskStore - In-memory storage for tasks."""

import sys
import os
from typing import Dict, List, Optional

# Add the src directory to the path so imports work correctly
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')))

from src.models.task import Task


class TaskStore:
    """Manages collection of tasks during application runtime.

    Provides O(1) lookup by task ID and maintains task state in memory
    for the duration of a single application session.
    """

    def __init__(self) -> None:
        """Initialize an empty task store with sequential ID counter."""
        self._tasks: Dict[int, Task] = {}
        self._next_id: int = 1

    def add_task(self, title: str, description: str = "") -> Task:
        """Create a new task with auto-generated ID.

        Args:
            title: Brief description of task (required).
            description: Detailed information about task (optional).

        Returns:
            The newly created Task object.
        """
        task = Task(
            id=self._next_id,
            title=title,
            description=description,
            is_complete=False,
        )
        self._tasks[self._next_id] = task
        self._next_id += 1
        return task

    def get_task(self, task_id: int) -> Optional[Task]:
        """Retrieve a task by its ID.

        Args:
            task_id: The unique identifier of task.

        Returns:
            The Task object if found, None otherwise.
        """
        return self._tasks.get(task_id)

    def get_all_tasks(self) -> List[Task]:
        """Retrieve all tasks in ID order.

        Returns:
            List of all tasks sorted by ID.
        """
        return [self._tasks[task_id] for task_id in sorted(self._tasks.keys())]

    def update_task(
        self, task_id: int, title: Optional[str], description: Optional[str]
    ) -> bool:
        """Update an existing task's title and/or description.

        Args:
            task_id: The unique identifier of task to update.
            title: New title (if provided), or None to keep current.
            description: New description (if provided), or None to keep current.

        Returns:
            True if task was found and updated, False otherwise.
        """
        task = self._tasks.get(task_id)
        if task is None:
            return False

        if title is not None:
            task.title = title
        if description is not None:
            task.description = description
        return True

    def delete_task(self, task_id: int) -> bool:
        """Delete a task by its ID.

        Args:
            task_id: The unique identifier of task to delete.

        Returns:
            True if task was found and deleted, False otherwise.
        """
        if task_id not in self._tasks:
            return False
        del self._tasks[task_id]
        return True

    def mark_complete(self, task_id: int) -> bool:
        """Mark a task as complete.

        Args:
            task_id: The unique identifier of task.

        Returns:
            True if task was found and updated, False otherwise.
        """
        task = self._tasks.get(task_id)
        if task is None:
            return False
        task.is_complete = True
        return True

    def mark_incomplete(self, task_id: int) -> bool:
        """Mark a task as incomplete.

        Args:
            task_id: The unique identifier of task.

        Returns:
            True if task was found and updated, False otherwise.
        """
        task = self._tasks.get(task_id)
        if task is None:
            return False
        task.is_complete = False
        return True
