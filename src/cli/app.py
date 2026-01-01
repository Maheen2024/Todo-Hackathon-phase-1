"""CLI application for Todo application."""

from typing import Optional

from models.task import Task
from store.task_store import TaskStore


class TodoCLI:
    """Command-line interface for Todo application."""

    def __init__(self) -> None:
        """Initialize CLI with a TaskStore."""
        self.store = TaskStore()

    def run(self) -> None:
        """Run main application loop."""
        while True:
            self._display_menu()
            choice = self._get_menu_choice()
            if choice == 7:
                self._handle_exit()
                break
            self._handle_choice(choice)

    def _display_menu(self) -> None:
        """Display main menu."""
        print("\n=== Todo Application ===")
        print("1. Add Task")
        print("2. View All Tasks")
        print("3. Update Task")
        print("4. Delete Task")
        print("5. Mark Task Complete")
        print("6. Mark Task Incomplete")
        print("7. Exit")

    def _get_menu_choice(self) -> int:
        """Get and validate menu choice from user."""
        while True:
            try:
                choice = int(input("\nEnter your choice (1-7): "))
                if 1 <= choice <= 7:
                    return choice
                print("Invalid choice. Please enter 1-7.")
            except ValueError:
                print("Invalid input. Please enter a number.")

    def _handle_choice(self, choice: int) -> None:
        """Handle user's menu choice."""
        handlers = {
            1: self._handle_add_task,
            2: self._handle_view_tasks,
            3: self._handle_update_task,
            4: self._handle_delete_task,
            5: self._handle_mark_complete,
            6: self._handle_mark_incomplete,
        }
        handler = handlers.get(choice)
        if handler:
            handler()

    def _handle_add_task(self) -> None:
        """Handle adding a new task."""
        title = self._get_non_empty_input("Enter task title: ")
        description = input("Enter task description (optional): ").strip()
        task = self.store.add_task(title, description)
        print(f"Task created successfully! (ID: {task.id})")

    def _handle_view_tasks(self) -> None:
        """Handle viewing all tasks."""
        tasks = self.store.get_all_tasks()
        if not tasks:
            print("\nNo tasks available. Add a task to get started!")
            return

        print(f"\n=== Tasks ({len(tasks)} total) ===\n")
        for task in tasks:
            self._display_task(task)
        print("--- End of tasks ---")

    def _display_task(self, task: Task) -> None:
        """Display a single task."""
        status = "[x]" if task.is_complete else "[ ]"
        print(f"{status} {task.id}. {task.title}")
        if task.description:
            print(f"    {task.description}")
        print()

    def _handle_update_task(self) -> None:
        """Handle updating a task."""
        task_id = self._get_valid_task_id("Enter task ID to update: ")
        if task_id is None:
            return

        task = self.store.get_task(task_id)
        if task is None:
            print(f"Error: Task with ID {task_id} not found.")
            return

        new_title = input("Enter new title (leave empty to keep current): ").strip()
        new_description = input("Enter new description (leave empty to keep current): ").strip()

        # Only update if user provided values
        title = new_title if new_title else None
        description = new_description if new_description else None

        if self.store.update_task(task_id, title, description):
            print(f"Task {task_id} updated successfully.")
        else:
            print(f"Error: Failed to update task {task_id}.")

    def _handle_delete_task(self) -> None:
        """Handle deleting a task."""
        task_id = self._get_valid_task_id("Enter task ID to delete: ")
        if task_id is None:
            return

        if self.store.delete_task(task_id):
            print(f"Task {task_id} deleted successfully.")
        else:
            print(f"Error: Task with ID {task_id} not found.")

    def _handle_mark_complete(self) -> None:
        """Handle marking a task as complete."""
        task_id = self._get_valid_task_id("Enter task ID to mark complete: ")
        if task_id is None:
            return

        if self.store.mark_complete(task_id):
            print(f"Task {task_id} marked as complete.")
        else:
            print(f"Error: Task with ID {task_id} not found.")

    def _handle_mark_incomplete(self) -> None:
        """Handle marking a task as incomplete."""
        task_id = self._get_valid_task_id("Enter task ID to mark incomplete: ")
        if task_id is None:
            return

        if self.store.mark_incomplete(task_id):
            print(f"Task {task_id} marked as incomplete.")
        else:
            print(f"Error: Task with ID {task_id} not found.")

    def _handle_exit(self) -> None:
        """Handle application exit."""
        print("\nGoodbye!")

    def _get_non_empty_input(self, prompt: str) -> str:
        """Get non-empty input from user."""
        while True:
            value = input(prompt).strip()
            if value:
                return value
            print("Error: Title cannot be empty. Please try again.")

    def _get_valid_task_id(self, prompt: str) -> Optional[int]:
        """Get a valid task ID from user."""
        while True:
            try:
                task_id = int(input(prompt))
                if task_id > 0:
                    return task_id
                print("Error: Task ID must be a positive number.")
            except ValueError:
                print("Error: Please enter a valid task ID.")
