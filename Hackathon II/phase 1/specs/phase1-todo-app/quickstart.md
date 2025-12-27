# Quickstart: Phase 1 Todo Application

**Date**: 2025-12-27
**Prerequisites**: Python 3.13+, UV package manager

## Installation

### 1. Clone/Navigate to Project

```bash
cd "F:/2/phase 1"
```

### 2. Initialize UV Project (if not done)

```bash
uv init
```

### 3. Install Dependencies

```bash
uv add rich
```

### 4. (Optional) Install Dev Dependencies

```bash
uv add --dev pytest
```

## Running the Application

### Start the Todo Manager

```bash
uv run python main.py
```

### Expected Output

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

Enter choice:
```

## Usage Examples

### Adding a Task

```
Enter choice: 1
Enter task title: Buy groceries
✓ Task Added!
```

### Listing Tasks

```
Enter choice: 2
┏━━━━┳━━━━━━━━━━━━━━━┳━━━━━━━━━━━┓
┃ ID ┃ Title         ┃ Status    ┃
┡━━━━╇━━━━━━━━━━━━━━━╇━━━━━━━━━━━┩
│  1 │ Buy groceries │ Pending   │
│  2 │ Clean room    │ Completed │
└────┴───────────────┴───────────┘
```

### Marking Complete

```
Enter choice: 3
Enter task ID: 1
✓ Task marked as complete!
```

### Deleting a Task

```
Enter choice: 4
Enter task ID: 1
✓ Task deleted!
```

### Exiting

```
Enter choice: 5
Goodbye!
```

## Project Structure

```
F:/2/phase 1/
├── main.py                     # Entry point
├── pyproject.toml              # UV configuration
├── src/
│   ├── __init__.py
│   ├── models/
│   │   ├── __init__.py
│   │   └── task.py             # Task dataclass
│   ├── services/
│   │   ├── __init__.py
│   │   └── task_repository.py  # Repository pattern
│   └── ui/
│       ├── __init__.py
│       ├── console.py          # Rich console wrapper
│       └── menu.py             # Menu handler
└── tests/                      # Optional pytest tests
```

## Running Tests (Optional)

```bash
uv run pytest
```

## Troubleshooting

### "ModuleNotFoundError: No module named 'rich'"

```bash
uv add rich
```

### "Python version not supported"

Ensure Python 3.13+ is installed:
```bash
python --version
```

### "uv: command not found"

Install UV:
```bash
pip install uv
```

## Notes

- **Data is not persistent**: All tasks are lost when the application exits
- **This is Phase 1**: No database, no file storage, in-memory only
- **Color support**: Works best in terminals that support ANSI colors
