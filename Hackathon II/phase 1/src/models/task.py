"""Task model and status enum for the Todo application.

Implements Task-ID: T008, T009, T010
"""

from dataclasses import dataclass, field
from enum import Enum


class TaskStatus(Enum):
    """Represents the lifecycle state of a task.

    Implements Task-ID: T008
    """

    PENDING = "Pending"
    COMPLETED = "Completed"


@dataclass
class Task:
    """Represents a single todo item.

    Implements Task-ID: T009

    Attributes:
        id: Unique identifier for the task (auto-generated).
        title: Description of the task (1-200 characters).
        status: Current state of the task (PENDING or COMPLETED).
    """

    id: int
    title: str
    status: TaskStatus = field(default=TaskStatus.PENDING)

    def is_completed(self) -> bool:
        """Check if the task is completed.

        Implements Task-ID: T010

        Returns:
            True if task status is COMPLETED, False otherwise.
        """
        return self.status == TaskStatus.COMPLETED

    def mark_complete(self) -> None:
        """Mark the task as completed.

        Implements Task-ID: T010
        """
        self.status = TaskStatus.COMPLETED
