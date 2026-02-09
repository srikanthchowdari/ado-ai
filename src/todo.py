#!/usr/bin/env python3
"""
A simple command-line to-do list application.

This module provides a CLI interface for managing a to-do list with support for
adding tasks and listing existing tasks. Tasks are persisted in a JSON file.
"""

import argparse
import json
import sys
from pathlib import Path
from datetime import datetime
from typing import Dict, List, Any


class TodoApp:
    """A simple to-do list application with JSON storage."""

    def __init__(self, tasks_file: str = "tasks.json"):
        """
        Initialize the TodoApp.

        Args:
            tasks_file: Path to the JSON file for storing tasks.
        """
        self.tasks_file = Path(tasks_file)
        self.tasks: List[Dict[str, Any]] = []
        self._load_tasks()

    def _load_tasks(self) -> None:
        """Load tasks from the JSON file."""
        if self.tasks_file.exists():
            try:
                with open(self.tasks_file, "r") as f:
                    self.tasks = json.load(f)
            except (json.JSONDecodeError, IOError) as e:
                print(f"Error loading tasks: {e}", file=sys.stderr)
                self.tasks = []
        else:
            self.tasks = []

    def _save_tasks(self) -> None:
        """Save tasks to the JSON file."""
        try:
            with open(self.tasks_file, "w") as f:
                json.dump(self.tasks, f, indent=2)
        except IOError as e:
            print(f"Error saving tasks: {e}", file=sys.stderr)

    def add_task(self, title: str, description: str = "") -> None:
        """
        Add a new task to the to-do list.

        Args:
            title: The title of the task.
            description: Optional description of the task.
        """
        task = {
            "id": len(self.tasks) + 1,
            "title": title,
            "description": description,
            "completed": False,
            "created_at": datetime.now().isoformat(),
        }
        self.tasks.append(task)
        self._save_tasks()
        print(f"✓ Task added: {title}")

    def list_tasks(self, show_completed: bool = True) -> None:
        """
        List all tasks.

        Args:
            show_completed: Whether to show completed tasks.
        """
        if not self.tasks:
            print("No tasks found.")
            return

        filtered_tasks = (
            self.tasks
            if show_completed
            else [t for t in self.tasks if not t["completed"]]
        )

        if not filtered_tasks:
            print("No pending tasks.")
            return

        print("\n" + "=" * 60)
        print("TO-DO LIST".center(60))
        print("=" * 60)

        for task in filtered_tasks:
            status = "✓" if task["completed"] else "○"
            print(f"{status} [{task['id']}] {task['title']}")
            if task["description"]:
                print(f"    {task['description']}")
        print("=" * 60 + "\n")

    def mark_complete(self, task_id: int) -> None:
        """
        Mark a task as completed.

        Args:
            task_id: The ID of the task to mark as completed.
        """
        for task in self.tasks:
            if task["id"] == task_id:
                task["completed"] = True
                self._save_tasks()
                print(f"✓ Task {task_id} marked as completed: {task['title']}")
                return
        print(f"Task {task_id} not found.")

    def delete_task(self, task_id: int) -> None:
        """
        Delete a task from the to-do list.

        Args:
            task_id: The ID of the task to delete.
        """
        for i, task in enumerate(self.tasks):
            if task["id"] == task_id:
                title = task["title"]
                self.tasks.pop(i)
                self._save_tasks()
                print(f"✓ Task deleted: {title}")
                return
        print(f"Task {task_id} not found.")


def main():
    """Main entry point for the CLI application."""
    parser = argparse.ArgumentParser(
        description="A simple command-line to-do list application.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python todo.py add "Buy groceries"
  python todo.py add "Complete project" --description "Finish by Friday"
  python todo.py list
  python todo.py list --pending
  python todo.py complete 1
  python todo.py delete 1
        """,
    )

    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    # Add command
    add_parser = subparsers.add_parser("add", help="Add a new task")
    add_parser.add_argument("title", help="Title of the task")
    add_parser.add_argument(
        "--description", "-d", default="", help="Description of the task"
    )

    # List command
    list_parser = subparsers.add_parser("list", help="List all tasks")
    list_parser.add_argument(
        "--pending",
        action="store_true",
        help="Show only pending tasks",
    )

    # Complete command
    complete_parser = subparsers.add_parser(
        "complete", help="Mark a task as completed"
    )
    complete_parser.add_argument("task_id", type=int, help="ID of the task")

    # Delete command
    delete_parser = subparsers.add_parser("delete", help="Delete a task")
    delete_parser.add_argument("task_id", type=int, help="ID of the task")

    args = parser.parse_args()

    app = TodoApp()

    if args.command == "add":
        app.add_task(args.title, args.description)
    elif args.command == "list":
        app.list_tasks(show_completed=not args.pending)
    elif args.command == "complete":
        app.mark_complete(args.task_id)
    elif args.command == "delete":
        app.delete_task(args.task_id)
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
