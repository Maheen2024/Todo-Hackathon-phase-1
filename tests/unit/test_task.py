"""Unit tests for Task model."""

import sys
import os
import pytest

# Add the src directory to the path so imports work correctly
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')))

from src.models.task import Task


class TestTaskInitialization:
    """Tests for Task initialization."""

    def test_create_task_with_all_fields(self) -> None:
        """Test creating a task with all fields."""
        task = Task(id=1, title="Buy milk", description="Get 2% milk", is_complete=False)
        assert task.id == 1
        assert task.title == "Buy milk"
        assert task.description == "Get 2% milk"
        assert task.is_complete is False

    def test_create_task_with_defaults(self) -> None:
        """Test creating a task with default values."""
        task = Task(id=1, title="Buy milk")
        assert task.id == 1
        assert task.title == "Buy milk"
        assert task.description == ""
        assert task.is_complete is False

    def test_create_task_complete(self) -> None:
        """Test creating a completed task."""
        task = Task(id=1, title="Buy milk", is_complete=True)
        assert task.is_complete is True

    def test_task_title_cannot_be_empty(self) -> None:
        """Test that empty title raises ValueError."""
        with pytest.raises(ValueError, match="cannot be empty"):
            Task(id=1, title="")

    def test_task_title_cannot_be_whitespace(self) -> None:
        """Test that whitespace-only title raises ValueError."""
        with pytest.raises(ValueError, match="cannot be empty"):
            Task(id=1, title="   ")


class TestTaskRepr:
    """Tests for Task __repr__ method."""

    def test_repr_shows_task_details(self) -> None:
        """Test that repr shows task details."""
        task = Task(id=1, title="Buy milk", is_complete=False)
        repr_str = repr(task)
        assert "Task" in repr_str
        assert "id=1" in repr_str
        assert "Buy milk" in repr_str


class TestTaskToDict:
    """Tests for Task to_dict method."""

    def test_to_dict_returns_dictionary(self) -> None:
        """Test that to_dict returns a dictionary."""
        task = Task(id=1, title="Buy milk", description="Get milk", is_complete=True)
        result = task.to_dict()

        assert isinstance(result, dict)
        assert result["id"] == 1
        assert result["title"] == "Buy milk"
        assert result["description"] == "Get milk"
        assert result["is_complete"] is True

    def test_to_dict_with_defaults(self) -> None:
        """Test to_dict with default values."""
        task = Task(id=1, title="Buy milk")
        result = task.to_dict()

        assert result["id"] == 1
        assert result["title"] == "Buy milk"
        assert result["description"] == ""
        assert result["is_complete"] is False
