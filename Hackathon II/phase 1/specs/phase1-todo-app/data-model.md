# Data Model: Phase 1 Todo Application

**Date**: 2025-12-27
**Source**: spec.md, plan.md, research.md

## Entities

### TaskStatus (Enum)

Represents the lifecycle state of a task.

| Value | Display | Description |
|-------|---------|-------------|
| `PENDING` | "Pending" | Task is not yet completed |
| `COMPLETED` | "Completed" | Task has been marked as done |

**Implementation**:
```python
from enum import Enum

class TaskStatus(Enum):
    PENDING = "Pending"
    COMPLETED = "Completed"
```

---

### Task (Entity)

The core domain entity representing a single todo item.

| Field | Type | Constraints | Description |
|-------|------|-------------|-------------|
| `id` | `int` | Required, unique, auto-generated | Unique identifier (1, 2, 3...) |
| `title` | `str` | Required, 1-200 chars | Task description |
| `status` | `TaskStatus` | Required, default=PENDING | Current task state |

**Validation Rules**:
- `title` must not be empty or whitespace-only
- `title` must not exceed 200 characters
- `id` is assigned by repository, not user

**Implementation**:
```python
from dataclasses import dataclass, field

@dataclass
class Task:
    id: int
    title: str
    status: TaskStatus = field(default=TaskStatus.PENDING)

    def is_completed(self) -> bool:
        return self.status == TaskStatus.COMPLETED

    def mark_complete(self) -> None:
        self.status = TaskStatus.COMPLETED
```

---

## Repository Interface

### TaskRepository

Manages the in-memory collection of tasks following the Repository Pattern.

**State**:
| Field | Type | Description |
|-------|------|-------------|
| `_tasks` | `list[Task]` | In-memory task storage |
| `_next_id` | `int` | Counter for generating unique IDs |

**Operations**:

| Method | Parameters | Returns | Description |
|--------|------------|---------|-------------|
| `add` | `title: str` | `Task` | Create and store a new task |
| `get_all` | - | `list[Task]` | Return all tasks |
| `get_by_id` | `task_id: int` | `Task \| None` | Find task by ID |
| `mark_complete` | `task_id: int` | `bool` | Mark task as complete, return success |
| `delete` | `task_id: int` | `bool` | Remove task, return success |

**Implementation**:
```python
class TaskRepository:
    def __init__(self) -> None:
        self._tasks: list[Task] = []
        self._next_id: int = 1

    def add(self, title: str) -> Task:
        """Create and store a new task.

        Implements Task-ID: T-XXX
        """
        task = Task(id=self._next_id, title=title.strip())
        self._next_id += 1
        self._tasks.append(task)
        return task

    def get_all(self) -> list[Task]:
        """Return all tasks.

        Implements Task-ID: T-XXX
        """
        return self._tasks.copy()

    def get_by_id(self, task_id: int) -> Task | None:
        """Find task by ID.

        Implements Task-ID: T-XXX
        """
        for task in self._tasks:
            if task.id == task_id:
                return task
        return None

    def mark_complete(self, task_id: int) -> bool:
        """Mark task as complete.

        Implements Task-ID: T-XXX
        """
        task = self.get_by_id(task_id)
        if task is None:
            return False
        if task.is_completed():
            return False  # Already completed
        task.mark_complete()
        return True

    def delete(self, task_id: int) -> bool:
        """Remove task from storage.

        Implements Task-ID: T-XXX
        """
        task = self.get_by_id(task_id)
        if task is None:
            return False
        self._tasks.remove(task)
        return True
```

---

## State Transitions

### Task Lifecycle

```
┌─────────────┐          mark_complete()          ┌─────────────┐
│   PENDING   │ ─────────────────────────────────▶│  COMPLETED  │
└─────────────┘                                   └─────────────┘
       │                                                 │
       │              delete()                           │
       └──────────────────┬──────────────────────────────┘
                          │
                          ▼
                    ┌───────────┐
                    │  DELETED  │
                    │ (removed) │
                    └───────────┘
```

**Transition Rules**:
- PENDING → COMPLETED: Via `mark_complete()`
- PENDING → DELETED: Via `delete()`
- COMPLETED → DELETED: Via `delete()`
- COMPLETED → PENDING: Not supported in Phase 1

---

## Relationships

```
┌─────────────────────┐         manages         ┌─────────────┐
│   TaskRepository    │ ──────────────────────▶ │    Task     │
│                     │         1:N             │             │
│ - _tasks: list      │                         │ - id        │
│ - _next_id: int     │                         │ - title     │
│                     │                         │ - status    │
└─────────────────────┘                         └─────────────┘
```

---

## Constraints Summary

| Constraint | Enforcement |
|------------|-------------|
| Unique IDs | Auto-incremented by TaskRepository |
| Title not empty | Validated before add() |
| Title max 200 chars | Validated before add() |
| No persistence | In-memory list clears on exit |
| No ID reuse | Counter never decrements |
