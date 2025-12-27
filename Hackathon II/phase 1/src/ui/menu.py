"""Menu handler for the Todo application with animations.

Implements Task-ID: T021, T023, T024, T025, T026, T030, T031, T032, T035, T036, T037,
                    T039, T040, T041, T042, T043, T045, T046, T047
Enhanced with beautiful animations and transitions.
"""

from src.services.task_repository import TaskRepository
from src.ui.console import TodoConsole


class MenuHandler:
    """Handles main menu loop and user flows with animations.

    Implements Task-ID: T021

    Orchestrates the application's main loop and routes user choices
    to appropriate action handlers with beautiful visual feedback.
    """

    def __init__(self, console: TodoConsole, repository: TaskRepository) -> None:
        """Initialize the menu handler.

        Implements Task-ID: T021

        Args:
            console: TodoConsole instance for UI output.
            repository: TaskRepository instance for data operations.
        """
        self._console = console
        self._repository = repository

    def _get_choice(self) -> str:
        """Get user's menu choice with styled prompt.

        Implements Task-ID: T023

        Returns:
            The user's input as a stripped string.
        """
        return self._console.input(
            "\n[bold magenta]🎯 Enter your choice:[/bold magenta] "
        ).strip()

    def _get_task_id_input(self) -> int | None:
        """Get a task ID from user input.

        Implements Task-ID: T039

        Returns:
            The task ID as an integer, or None if input is invalid.
        """
        try:
            task_id_str = self._console.input(
                "[bold cyan]🔢 Enter task ID:[/bold cyan] "
            ).strip()
            return int(task_id_str)
        except ValueError:
            return None

    def add_task_flow(self) -> None:
        """Handle the add task user journey with animation.

        Implements Task-ID: T030, T031

        Prompts for task title, validates input, and adds to repository.
        """
        self._console.print("\n[bold cyan]📝 Add New Task[/bold cyan]")
        self._console.print("[dim]─────────────────────[/dim]")
        
        title = self._console.input(
            "[bold white]✏️  Enter task title:[/bold white] "
        ).strip()

        # Validate empty title
        if not title:
            self._console.error("Task title cannot be empty")
            return

        try:
            self._console.show_spinner("Adding your task...", duration=0.5)
            self._repository.add(title)
            self._console.success("Task Added Successfully!")
        except ValueError as e:
            self._console.error(f"Invalid Input: {e}")

    def list_tasks_flow(self) -> None:
        """Handle the list tasks user journey with animation.

        Implements Task-ID: T035, T036

        Retrieves all tasks and displays them, or shows warning if empty.
        """
        self._console.show_spinner("Fetching your tasks...", duration=0.5)
        tasks = self._repository.get_all()

        if not tasks:
            self._console.warning("No tasks found. Add some tasks first!")
            return

        self._console.display_tasks(tasks)

    def complete_task_flow(self) -> None:
        """Handle the mark complete user journey with animation.

        Implements Task-ID: T040, T041, T042

        Prompts for task ID and marks the task as complete.
        """
        self._console.print("\n[bold green]✅ Mark Task Complete[/bold green]")
        self._console.print("[dim]───────────────────────[/dim]")
        
        task_id = self._get_task_id_input()

        if task_id is None:
            self._console.error("Please enter a valid number")
            return

        # Check if task exists first to give appropriate message
        task = self._repository.get_by_id(task_id)
        if task is None:
            self._console.error("Task not found!")
            return

        if task.is_completed():
            self._console.warning("Task is already completed")
            return

        self._console.show_spinner("Marking task complete...", duration=0.5)
        self._repository.mark_complete(task_id)
        self._console.success(f"Task #{task_id} marked as complete! 🎉")

    def delete_task_flow(self) -> None:
        """Handle the delete task user journey with animation.

        Implements Task-ID: T045, T046

        Prompts for task ID and deletes the task.
        """
        self._console.print("\n[bold yellow]🗑️  Delete Task[/bold yellow]")
        self._console.print("[dim]────────────────[/dim]")
        
        task_id = self._get_task_id_input()

        if task_id is None:
            self._console.error("Please enter a valid number")
            return

        self._console.show_spinner("Deleting task...", duration=0.5)
        
        if self._repository.delete(task_id):
            self._console.success("Task deleted successfully!")
        else:
            self._console.error("Task not found!")

    def run(self) -> None:
        """Start the main menu loop with beautiful transitions.

        Implements Task-ID: T024, T025, T026, T032, T037, T043, T047

        Displays menu, routes user choices, and handles exit.
        """
        while True:
            self._console.display_menu()
            choice = self._get_choice()

            if choice == "1":
                self.add_task_flow()
            elif choice == "2":
                self.list_tasks_flow()
            elif choice == "3":
                self.complete_task_flow()
            elif choice == "4":
                self.delete_task_flow()
            elif choice == "5":
                self._console.goodbye()
                break
            else:
                self._console.error("Invalid option. Please choose 1-5")
