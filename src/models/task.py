"""Task model representing a single todo item."""

from dataclasses import dataclass
from typing import Optional


@dataclass
class Task:
    """Represents a single todo item managed by the system.

    Attributes:
        id: Unique identifier assigned by the system.
        title: Brief description of the task.
        description: Detailed information about the task.
        is_complete: Completion status.
    """

    id: int
    title: str
    description: str = ""
    is_complete: bool = False

    def __post_init__(self) -> None:
        """Validate task after initialization."""
        if not self.title or not self.title.strip():
            raise ValueError("Task title cannot be empty")

    def __repr__(self) -> str:
        """Return a string representation for debugging."""
        status = "x" if self.is_complete else " "
        return f"Task(id={self.id}, title={self.title!r}, is_complete={self.is_complete})"

    def to_dict(self) -> dict:
        """Convert task to dictionary for serialization."""
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "is_complete": self.is_complete,
        }
