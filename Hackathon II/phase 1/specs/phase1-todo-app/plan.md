# Implementation Plan: Phase 1 Todo Application

**Branch**: `phase1-todo-app` | **Date**: 2025-12-27 | **Spec**: [spec.md](./spec.md)
**Input**: Feature specification from `/specs/phase1-todo-app/spec.md`

## Summary

Build an in-memory console-based Todo application using Python 3.13+ with the `rich` library for CLI formatting. The application will support adding, listing, completing, and deleting tasks through a menu-driven interface. All data is volatile and stored in Python lists using the Repository Pattern.

## Technical Context

**Language/Version**: Python 3.13+
**Primary Dependencies**: rich (CLI formatting)
**Storage**: In-Memory (Python lists/dictionaries) - NO database
**Testing**: pytest (optional)
**Target Platform**: Windows/Linux/macOS console
**Project Type**: Single project (CLI application)
**Performance Goals**: Instant response for all operations (<100ms)
**Constraints**: No persistence, data clears on exit, max 200 char task titles
**Scale/Scope**: Single user, single session, hundreds of tasks max

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

| Principle | Status | Verification |
|-----------|--------|--------------|
| **I. Spec-First** | ✅ PASS | Spec created before plan, all features mapped to user stories |
| **II. Agentic Workflow** | ✅ PASS | Using Architect agent for planning phase |
| **III. Simplicity** | ✅ PASS | In-memory only, no database, CLI-only interface |
| **Tech Stack: Python 3.13+** | ✅ PASS | Will use Python 3.13+ |
| **Tech Stack: UV** | ✅ PASS | Will use UV for package management |
| **Tech Stack: rich** | ✅ PASS | All output via rich library |
| **Architecture: In-Memory** | ✅ PASS | No SQL, SQLite, JSON, or file storage |
| **Architecture: Repository Pattern** | ✅ PASS | TaskRepository class for data operations |
| **Coding: Type Hints** | ✅ PASS | All functions will have type hints |
| **Coding: Task ID Traceability** | ✅ PASS | Every function will reference its Task ID |
| **UI/UX: rich library** | ✅ PASS | Using rich.console and rich.table |
| **UI/UX: Main Menu Loop** | ✅ PASS | Continuous loop until Exit |
| **UI/UX: Color Feedback** | ✅ PASS | Green=Success, Red=Error, Yellow=Warning |

**GATE STATUS: ✅ ALL PASSED** - Proceeding to Phase 0

## Project Structure

### Documentation (this feature)

```text
specs/phase1-todo-app/
├── spec.md              # Feature specification
├── plan.md              # This file
├── research.md          # Phase 0 output
├── data-model.md        # Phase 1 output
├── quickstart.md        # Phase 1 output
└── contracts/           # Phase 1 output (internal API contracts)
```

### Source Code (repository root)

```text
project-root/
├── main.py              # Entry point
├── pyproject.toml       # UV project configuration
├── src/
│   ├── __init__.py
│   ├── models/
│   │   ├── __init__.py
│   │   └── task.py      # Task dataclass
│   ├── services/
│   │   ├── __init__.py
│   │   └── task_repository.py  # TaskRepository class
│   └── ui/
│       ├── __init__.py
│       ├── console.py   # Rich console wrapper
│       └── menu.py      # Main menu and flows
└── tests/
    ├── __init__.py
    ├── unit/
    │   └── test_task_repository.py
    └── integration/
        └── test_menu_flows.py
```

**Structure Decision**: Single project structure with clear separation:
- `src/models/` for data classes
- `src/services/` for business logic (Repository Pattern)
- `src/ui/` for CLI presentation layer

## Complexity Tracking

> **No violations detected** - Design follows all constitution constraints.

| Aspect | Approach | Justification |
|--------|----------|---------------|
| Repository Pattern | Required by Constitution | Decouples business logic from UI |
| In-Memory Storage | Required by Constitution | Phase 1 constraint |
| rich Library | Required by Constitution | Enhanced CLI experience |

## Component Design

### Task Model

```python
from dataclasses import dataclass
from enum import Enum

class TaskStatus(Enum):
    PENDING = "Pending"
    COMPLETED = "Completed"

@dataclass
class Task:
    id: int
    title: str
    status: TaskStatus = TaskStatus.PENDING
```

### TaskRepository Service

```python
class TaskRepository:
    def __init__(self) -> None:
        self._tasks: list[Task] = []
        self._next_id: int = 1

    def add(self, title: str) -> Task: ...
    def get_all(self) -> list[Task]: ...
    def get_by_id(self, task_id: int) -> Task | None: ...
    def mark_complete(self, task_id: int) -> bool: ...
    def delete(self, task_id: int) -> bool: ...
```

### UI Components

```python
class TodoConsole:
    """Wrapper for rich console with project-specific styling."""
    def success(self, message: str) -> None: ...
    def error(self, message: str) -> None: ...
    def warning(self, message: str) -> None: ...
    def display_tasks(self, tasks: list[Task]) -> None: ...
    def display_menu(self) -> None: ...

class MenuHandler:
    """Handles main menu loop and user flows."""
    def run(self) -> None: ...
    def add_task_flow(self) -> None: ...
    def list_tasks_flow(self) -> None: ...
    def complete_task_flow(self) -> None: ...
    def delete_task_flow(self) -> None: ...
```

## Dependencies

```toml
[project]
name = "evolution-of-todo"
version = "0.1.0"
requires-python = ">=3.13"
dependencies = [
    "rich>=13.0.0",
]

[project.optional-dependencies]
dev = [
    "pytest>=8.0.0",
]
```

## Next Steps

1. **Phase 0**: Generate `research.md` (rich library patterns)
2. **Phase 1**: Generate `data-model.md`, `contracts/`, `quickstart.md`
3. **Phase 2**: Generate `tasks.md` via `/sp.tasks`
4. **Phase 3**: Implement via `/sp.implement`
