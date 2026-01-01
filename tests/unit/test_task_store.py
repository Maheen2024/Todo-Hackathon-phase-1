"""Unit tests for TaskStore."""

import sys
import os
import pytest

# Add the src directory to the path so imports work correctly
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')))

from src.store.task_store import TaskStore


class TestTaskStoreAddTask:
    """Tests for TaskStore.add_task method."""

    def test_add_task_creates_task_with_correct_fields(self) -> None:
        """Test that add_task creates a task with correct fields."""
        store = TaskStore()
        task = store.add_task("Buy milk", "Get 2% milk")

        assert task.id == 1
        assert task.title == "Buy milk"
        assert task.description == "Get 2% milk"
        assert task.is_complete is False

    def test_add_task_assigns_unique_ids(self) -> None:
        """Test that each task gets a unique ID."""
        store = TaskStore()
        task1 = store.add_task("Task 1")
        task2 = store.add_task("Task 2")
        task3 = store.add_task("Task 3")

        assert task1.id == 1
        assert task2.id == 2
        assert task3.id == 3

    def test_add_task_with_empty_description(self) -> None:
        """Test adding a task with empty description."""
        store = TaskStore()
        task = store.add_task("Buy milk")

        assert task.description == ""

    def test_add_multiple_tasks_stores_correctly(self) -> None:
        """Test adding multiple tasks stores them correctly."""
        store = TaskStore()
        store.add_task("Task 1")
        store.add_task("Task 2")
        store.add_task("Task 3")

        all_tasks = store.get_all_tasks()
        assert len(all_tasks) == 3
        assert all_tasks[0].title == "Task 1"
        assert all_tasks[1].title == "Task 2"
        assert all_tasks[2].title == "Task 3"


class TestTaskStoreGetTask:
    """Tests for TaskStore.get_task method."""

    def test_get_task_returns_task(self) -> None:
        """Test that get_task returns the correct task."""
        store = TaskStore()
        store.add_task("Buy milk")
        task = store.get_task(1)

        assert task is not None
        assert task.title == "Buy milk"

    def test_get_task_returns_none_for_nonexistent(self) -> None:
        """Test that get_task returns None for non-existent ID."""
        store = TaskStore()
        task = store.get_task(999)

        assert task is None

    def test_get_task_after_multiple_adds(self) -> None:
        """Test getting task after adding multiple tasks."""
        store = TaskStore()
        store.add_task("Task 1")
        store.add_task("Task 2")
        store.add_task("Task 3")

        task = store.get_task(2)
        assert task is not None
        assert task.title == "Task 2"


class TestTaskStoreGetAllTasks:
    """Tests for TaskStore.get_all_tasks method."""

    def test_get_all_tasks_returns_empty_list_initially(self) -> None:
        """Test that get_all_tasks returns empty list for new store."""
        store = TaskStore()
        tasks = store.get_all_tasks()

        assert tasks == []

    def test_get_all_tasks_returns_tasks_in_id_order(self) -> None:
        """Test that get_all_tasks returns tasks sorted by ID."""
        store = TaskStore()
        store.add_task("Third")
        store.add_task("First")
        store.add_task("Second")

        tasks = store.get_all_tasks()
        assert len(tasks) == 3
        assert tasks[0].id == 1
        assert tasks[1].id == 2
        assert tasks[2].id == 3


class TestTaskStoreUpdateTask:
    """Tests for TaskStore.update_task method."""

    def test_update_task_title(self) -> None:
        """Test updating task title."""
        store = TaskStore()
        store.add_task("Original title")
        result = store.update_task(1, "New title", None)

        assert result is True
        task = store.get_task(1)
        assert task is not None
        assert task.title == "New title"

    def test_update_task_description(self) -> None:
        """Test updating task description."""
        store = TaskStore()
        store.add_task("Task", "Original description")
        result = store.update_task(1, None, "New description")

        assert result is True
        task = store.get_task(1)
        assert task is not None
        assert task.description == "New description"

    def test_update_task_preserves_is_complete(self) -> None:
        """Test that update does not change is_complete."""
        store = TaskStore()
        store.add_task("Task")
        store.mark_complete(1)
        store.update_task(1, "New title", None)

        task = store.get_task(1)
        assert task is not None
        assert task.is_complete is True

    def test_update_task_returns_false_for_nonexistent(self) -> None:
        """Test that update returns False for non-existent task."""
        store = TaskStore()
        result = store.update_task(999, "New title", None)

        assert result is False


class TestTaskStoreDeleteTask:
    """Tests for TaskStore.delete_task method."""

    def test_delete_task_removes_task(self) -> None:
        """Test that delete_task removes a task."""
        store = TaskStore()
        store.add_task("Task to delete")
        result = store.delete_task(1)

        assert result is True
        assert store.get_task(1) is None

    def test_delete_task_returns_false_for_nonexistent(self) -> None:
        """Test that delete returns False for non-existent task."""
        store = TaskStore()
        result = store.delete_task(999)

        assert result is False

    def test_delete_one_task_keeps_others(self) -> None:
        """Test that deleting one task keeps others intact."""
        store = TaskStore()
        store.add_task("Task 1")
        store.add_task("Task 2")
        store.add_task("Task 3")

        store.delete_task(2)

        tasks = store.get_all_tasks()
        assert len(tasks) == 2
        assert tasks[0].id == 1
        assert tasks[1].id == 3


class TestTaskStoreMarkComplete:
    """Tests for TaskStore.mark_complete method."""

    def test_mark_complete_changes_status(self) -> None:
        """Test that mark_complete changes is_complete to True."""
        store = TaskStore()
        store.add_task("Task")
        result = store.mark_complete(1)

        assert result is True
        task = store.get_task(1)
        assert task is not None
        assert task.is_complete is True

    def test_mark_complete_returns_false_for_nonexistent(self) -> None:
        """Test that mark_complete returns False for non-existent task."""
        store = TaskStore()
        result = store.mark_complete(999)

        assert result is False


class TestTaskStoreMarkIncomplete:
    """Tests for TaskStore.mark_incomplete method."""

    def test_mark_incomplete_changes_status(self) -> None:
        """Test that mark_incomplete changes is_complete to False."""
        store = TaskStore()
        store.add_task("Task")
        store.mark_complete(1)
        result = store.mark_incomplete(1)

        assert result is True
        task = store.get_task(1)
        assert task is not None
        assert task.is_complete is False

    def test_mark_incomplete_returns_false_for_nonexistent(self) -> None:
        """Test that mark_incomplete returns False for non-existent task."""
        store = TaskStore()
        result = store.mark_incomplete(999)

        assert result is False
