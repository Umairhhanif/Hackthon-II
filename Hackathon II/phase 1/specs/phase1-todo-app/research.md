# Research: Phase 1 Todo Application

**Date**: 2025-12-27
**Purpose**: Resolve technical decisions and best practices for implementation

## Research Tasks

### 1. Rich Library - Table Formatting

**Decision**: Use `rich.table.Table` for task listing

**Rationale**:
- Built-in support for colored cells and styling
- Automatic column width calculation
- Supports strikethrough for completed tasks via `[dim strikethrough]`

**Implementation Pattern**:
```python
from rich.table import Table
from rich.console import Console

console = Console()

table = Table(title="Tasks")
table.add_column("ID", style="cyan", justify="right")
table.add_column("Title", style="white")
table.add_column("Status", justify="center")

# For pending tasks
table.add_row("1", "Buy groceries", "[yellow]Pending[/yellow]")

# For completed tasks
table.add_row("2", "[dim strikethrough]Clean room[/dim strikethrough]", "[green]Completed[/green]")

console.print(table)
```

**Alternatives Considered**:
- Plain print with string formatting → Rejected: No color support
- Tabulate library → Rejected: Constitution requires rich

---

### 2. Rich Library - Menu Panel

**Decision**: Use `rich.panel.Panel` for main menu display

**Rationale**:
- Creates visual boundary for menu options
- Supports title and subtitle
- Consistent with constitution's UI guidelines

**Implementation Pattern**:
```python
from rich.panel import Panel
from rich.console import Console

console = Console()

menu_text = """
[cyan]1.[/cyan] Add Task
[cyan]2.[/cyan] List Tasks
[cyan]3.[/cyan] Mark Complete
[cyan]4.[/cyan] Delete Task
[red]5.[/red] Exit
"""

panel = Panel(menu_text, title="[bold cyan]Todo Manager[/bold cyan]", border_style="cyan")
console.print(panel)
```

**Alternatives Considered**:
- Simple print statements → Rejected: Constitution requires rich formatting
- Rich tree structure → Rejected: Overkill for simple menu

---

### 3. Input Handling Pattern

**Decision**: Use standard `input()` with rich prompt styling

**Rationale**:
- Simple and sufficient for Phase 1
- Can be styled with rich Console.input() if needed
- No need for complex input libraries

**Implementation Pattern**:
```python
from rich.console import Console
from rich.prompt import Prompt

console = Console()

# Option 1: Simple input with styled prompt
console.print("[bold cyan]Enter choice:[/bold cyan] ", end="")
choice = input().strip()

# Option 2: Rich Prompt (recommended)
choice = Prompt.ask("[bold cyan]Enter choice[/bold cyan]")
```

**Alternatives Considered**:
- questionary library → Rejected: Extra dependency not needed
- click prompts → Rejected: Overkill for simple menu

---

### 4. ID Generation Strategy

**Decision**: Auto-incrementing integer starting at 1, never reused

**Rationale**:
- Simple and predictable
- Matches user expectations
- Constitution doesn't require UUIDs
- Never reusing prevents confusion

**Implementation Pattern**:
```python
class TaskRepository:
    def __init__(self) -> None:
        self._tasks: list[Task] = []
        self._next_id: int = 1  # Auto-increment counter

    def add(self, title: str) -> Task:
        task = Task(id=self._next_id, title=title)
        self._next_id += 1  # Always increment, even if task deleted later
        self._tasks.append(task)
        return task
```

**Alternatives Considered**:
- UUID → Rejected: Overkill for in-memory app
- Reusing deleted IDs → Rejected: Can cause confusion
- List index as ID → Rejected: Changes on deletion

---

### 5. Error Handling Pattern

**Decision**: Validate at service layer, display at UI layer

**Rationale**:
- Separation of concerns
- Repository returns None or False for not-found cases
- UI layer translates to user-friendly messages

**Implementation Pattern**:
```python
# Service layer (TaskRepository)
def get_by_id(self, task_id: int) -> Task | None:
    for task in self._tasks:
        if task.id == task_id:
            return task
    return None  # Not found

# UI layer (MenuHandler)
def complete_task_flow(self) -> None:
    task_id = self._get_task_id_input()
    if task_id is None:
        self.console.error("Invalid Input: Please enter a valid number.")
        return

    if self.repository.mark_complete(task_id):
        self.console.success("Task marked as complete!")
    else:
        self.console.error("Task not found!")
```

**Alternatives Considered**:
- Raise exceptions → Rejected: Overkill for simple validation
- Return error codes → Rejected: Less Pythonic

---

## Summary of Decisions

| Topic | Decision | Key Reason |
|-------|----------|------------|
| Tables | `rich.table.Table` | Constitution requirement |
| Menu | `rich.panel.Panel` | Visual consistency |
| Input | `rich.prompt.Prompt` | Styled prompts |
| IDs | Auto-increment, never reuse | Simplicity |
| Errors | None/False returns | Clean separation |

## Dependencies Confirmed

```
rich>=13.0.0  (for Table, Panel, Console, Prompt)
```

No additional dependencies needed beyond constitution requirements.
