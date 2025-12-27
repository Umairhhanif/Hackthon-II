"""Task repository for in-memory task storage.

Implements Task-ID: T012, T013, T014, T015, T038, T044
"""

from src.models.task import Task, TaskStatus


class TaskRepository:
    """Manages the in-memory collection of tasks using the Repository Pattern.

    Implements Task-ID: T012

    Attributes:
        _tasks: Internal list storing all tasks.
        _next_id: Counter for generating unique task IDs.
    """

    def __init__(self) -> None:
        """Initialize an empty task repository.

        Implements Task-ID: T012
        """
        self._tasks: list[Task] = []
        self._next_id: int = 1

    def add(self, title: str) -> Task:
        """Create and store a new task.

        Implements Task-ID: T013, T029

        Args:
            title: The task description (1-200 characters).

        Returns:
            The newly created Task object.

        Raises:
            ValueError: If title is empty or exceeds 200 characters.
        """
        # Validate title
        stripped_title = title.strip()
        if not stripped_title:
            raise ValueError("Title cannot be empty")
        if len(stripped_title) > 200:
            raise ValueError("Title too long (max 200 characters)")

        # Create and store task
        task = Task(id=self._next_id, title=stripped_title)
        self._next_id += 1
        self._tasks.append(task)
        return task

    def get_all(self) -> list[Task]:
        """Retrieve all tasks in the repository.

        Implements Task-ID: T014

        Returns:
            A copy of the internal task list.
        """
        return self._tasks.copy()

    def get_by_id(self, task_id: int) -> Task | None:
        """Find a specific task by its ID.

        Implements Task-ID: T015

        Args:
            task_id: The unique identifier of the task.

        Returns:
            The Task if found, None otherwise.
        """
        for task in self._tasks:
            if task.id == task_id:
                return task
        return None

    def mark_complete(self, task_id: int) -> bool:
        """Mark a task as completed.

        Implements Task-ID: T038

        Args:
            task_id: The unique identifier of the task to complete.

        Returns:
            True if task was marked complete, False if not found or already completed.
        """
        task = self.get_by_id(task_id)
        if task is None:
            return False
        if task.is_completed():
            return False  # Already completed
        task.mark_complete()
        return True

    def delete(self, task_id: int) -> bool:
        """Remove a task from the repository.

        Implements Task-ID: T044

        Args:
            task_id: The unique identifier of the task to delete.

        Returns:
            True if task was deleted, False if not found.
        """
        task = self.get_by_id(task_id)
        if task is None:
            return False
        self._tasks.remove(task)
        return True
