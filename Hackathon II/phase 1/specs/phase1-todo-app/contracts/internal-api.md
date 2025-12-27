# Internal API Contracts: Phase 1 Todo Application

**Date**: 2025-12-27
**Purpose**: Define internal interfaces between layers (UI → Service → Model)

> Note: This is a CLI application, not a web API. These contracts define internal
> Python function interfaces, not HTTP endpoints.

## Service Layer Contracts

### TaskRepository Interface

The repository is the single source of truth for task operations.

---

#### `add(title: str) -> Task`

**Purpose**: Create a new task with the given title.

**Input**:
| Parameter | Type | Constraints |
|-----------|------|-------------|
| `title` | `str` | Non-empty, max 200 chars, stripped |

**Output**: `Task` object with assigned ID and PENDING status

**Errors**:
| Condition | Response |
|-----------|----------|
| Empty title | Raise `ValueError("Title cannot be empty")` |
| Title > 200 chars | Raise `ValueError("Title too long")` |

**Example**:
```python
task = repository.add("Buy groceries")
# Returns: Task(id=1, title="Buy groceries", status=TaskStatus.PENDING)
```

---

#### `get_all() -> list[Task]`

**Purpose**: Retrieve all tasks in the repository.

**Input**: None

**Output**: List of all `Task` objects (copy of internal list)

**Errors**: None (empty list is valid)

**Example**:
```python
tasks = repository.get_all()
# Returns: [Task(id=1, ...), Task(id=2, ...)]
# Returns: [] if no tasks
```

---

#### `get_by_id(task_id: int) -> Task | None`

**Purpose**: Find a specific task by its ID.

**Input**:
| Parameter | Type | Constraints |
|-----------|------|-------------|
| `task_id` | `int` | Positive integer |

**Output**: `Task` if found, `None` if not found

**Errors**: None (not found returns None)

**Example**:
```python
task = repository.get_by_id(1)
# Returns: Task(id=1, ...) or None
```

---

#### `mark_complete(task_id: int) -> bool`

**Purpose**: Change task status from PENDING to COMPLETED.

**Input**:
| Parameter | Type | Constraints |
|-----------|------|-------------|
| `task_id` | `int` | Positive integer |

**Output**:
| Result | Meaning |
|--------|---------|
| `True` | Task was marked complete |
| `False` | Task not found OR already completed |

**Errors**: None (failure returns False)

**Example**:
```python
success = repository.mark_complete(1)
# Returns: True if task 1 was pending and is now complete
# Returns: False if task 1 not found or already complete
```

---

#### `delete(task_id: int) -> bool`

**Purpose**: Remove a task from the repository.

**Input**:
| Parameter | Type | Constraints |
|-----------|------|-------------|
| `task_id` | `int` | Positive integer |

**Output**:
| Result | Meaning |
|--------|---------|
| `True` | Task was deleted |
| `False` | Task not found |

**Errors**: None (failure returns False)

**Example**:
```python
success = repository.delete(1)
# Returns: True if task 1 existed and was removed
# Returns: False if task 1 not found
```

---

## UI Layer Contracts

### TodoConsole Interface

Abstracts rich console operations with project-specific styling.

---

#### `success(message: str) -> None`

**Purpose**: Display a success message in green.

**Style**: `[green]{message}[/green]`

---

#### `error(message: str) -> None`

**Purpose**: Display an error message in bold red.

**Style**: `[bold red]{message}[/bold red]`

---

#### `warning(message: str) -> None`

**Purpose**: Display a warning message in yellow.

**Style**: `[yellow]{message}[/yellow]`

---

#### `display_tasks(tasks: list[Task]) -> None`

**Purpose**: Display tasks in a formatted rich table.

**Table Structure**:
| Column | Style | Content |
|--------|-------|---------|
| ID | cyan, right-aligned | Task ID |
| Title | white (pending) / dim strikethrough (completed) | Task title |
| Status | yellow (pending) / green (completed) | Status text |

---

#### `display_menu() -> None`

**Purpose**: Display the main menu in a rich panel.

**Panel Content**:
```
╭──────────────────────────╮
│      Todo Manager        │
├──────────────────────────┤
│  1. Add Task             │
│  2. List Tasks           │
│  3. Mark Complete        │
│  4. Delete Task          │
│  5. Exit                 │
╰──────────────────────────╯
```

---

### MenuHandler Interface

Orchestrates the main application loop and user flows.

---

#### `run() -> None`

**Purpose**: Start the main menu loop.

**Behavior**:
1. Display menu
2. Get user choice
3. Route to appropriate flow
4. Repeat until Exit selected

---

#### `add_task_flow() -> None`

**Purpose**: Handle the add task user journey.

**Flow**:
1. Prompt for task title
2. Validate input
3. Add to repository
4. Display success/error

---

#### `list_tasks_flow() -> None`

**Purpose**: Handle the list tasks user journey.

**Flow**:
1. Get all tasks from repository
2. If empty, show warning
3. If tasks exist, display in table

---

#### `complete_task_flow() -> None`

**Purpose**: Handle the mark complete user journey.

**Flow**:
1. Prompt for task ID
2. Validate numeric input
3. Mark complete in repository
4. Display success/error

---

#### `delete_task_flow() -> None`

**Purpose**: Handle the delete task user journey.

**Flow**:
1. Prompt for task ID
2. Validate numeric input
3. Delete from repository
4. Display success/error
