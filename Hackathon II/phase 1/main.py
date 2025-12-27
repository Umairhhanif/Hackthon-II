"""Entry point for the Evolution of Todo application.

Implements Task-ID: T028
"""

from src.services.task_repository import TaskRepository
from src.ui.console import TodoConsole
from src.ui.menu import MenuHandler


def main() -> None:
    """Initialize components and start the application.

    Implements Task-ID: T028
    """
    # Initialize components
    console = TodoConsole()
    repository = TaskRepository()
    menu = MenuHandler(console, repository)

    # Start the application
    menu.run()


if __name__ == "__main__":
    main()
