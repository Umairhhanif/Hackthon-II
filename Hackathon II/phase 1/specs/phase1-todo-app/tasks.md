# Tasks: Phase 1 Todo Application

**Input**: Design documents from `/specs/phase1-todo-app/`
**Prerequisites**: plan.md (required), spec.md (required), data-model.md, contracts/internal-api.md

**Tests**: Tests are OPTIONAL - not explicitly requested in feature specification.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- Paths follow plan.md structure: `src/models/`, `src/services/`, `src/ui/`

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [X] T001 Create project directory structure: `src/`, `src/models/`, `src/services/`, `src/ui/`, `tests/`
- [X] T002 Initialize UV project with `pyproject.toml` (name: evolution-of-todo, python>=3.13)
- [X] T003 [P] Add rich>=13.0.0 dependency via UV
- [X] T004 [P] Create `src/__init__.py` package marker
- [X] T005 [P] Create `src/models/__init__.py` package marker
- [X] T006 [P] Create `src/services/__init__.py` package marker
- [X] T007 [P] Create `src/ui/__init__.py` package marker

**Checkpoint**: Project structure ready for model implementation

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [X] T008 Create TaskStatus enum in `src/models/task.py` with PENDING and COMPLETED values
- [X] T009 Create Task dataclass in `src/models/task.py` with id, title, status fields and type hints
- [X] T010 Add is_completed() and mark_complete() methods to Task class in `src/models/task.py`
- [X] T011 Export Task and TaskStatus from `src/models/__init__.py`
- [X] T012 Create TaskRepository class skeleton in `src/services/task_repository.py` with __init__ method
- [X] T013 Implement TaskRepository.add() method in `src/services/task_repository.py`
- [X] T014 Implement TaskRepository.get_all() method in `src/services/task_repository.py`
- [X] T015 Implement TaskRepository.get_by_id() method in `src/services/task_repository.py`
- [X] T016 Export TaskRepository from `src/services/__init__.py`
- [X] T017 Create TodoConsole class in `src/ui/console.py` with rich.console.Console wrapper
- [X] T018 Implement TodoConsole.success() method with green styling in `src/ui/console.py`
- [X] T019 Implement TodoConsole.error() method with bold red styling in `src/ui/console.py`
- [X] T020 Implement TodoConsole.warning() method with yellow styling in `src/ui/console.py`

**Checkpoint**: Foundation ready - Core models, repository basics, and console utilities complete

---

## Phase 3: User Story 5 - Main Menu Navigation (Priority: P1) 🎯 MVP Foundation

**Goal**: Create the main menu loop that serves as the application shell

**Independent Test**: Run app, verify menu displays, enter invalid option, verify error, select Exit, verify termination

### Implementation for User Story 5

- [X] T021 [US5] Create MenuHandler class skeleton in `src/ui/menu.py` with __init__ accepting TodoConsole and TaskRepository
- [X] T022 [US5] Implement TodoConsole.display_menu() with rich Panel in `src/ui/console.py`
- [X] T023 [US5] Implement MenuHandler._get_choice() for user input with Prompt in `src/ui/menu.py`
- [X] T024 [US5] Implement MenuHandler.run() main loop with menu display and routing in `src/ui/menu.py`
- [X] T025 [US5] Add invalid option handling in MenuHandler.run() with error message in `src/ui/menu.py`
- [X] T026 [US5] Add Exit option handling with "Goodbye!" message in `src/ui/menu.py`
- [X] T027 [US5] Export MenuHandler and TodoConsole from `src/ui/__init__.py`
- [X] T028 [US5] Create main.py entry point that initializes components and calls MenuHandler.run()

**Checkpoint**: Application runs with menu loop, handles invalid input, can exit cleanly

---

## Phase 4: User Story 1 - Add New Task (Priority: P1) 🎯 MVP

**Goal**: Enable users to add tasks with titles

**Independent Test**: Select "Add Task", enter title, verify success message, list tasks to confirm

### Implementation for User Story 1

- [X] T029 [US1] Add title validation in TaskRepository.add() - empty check, max 200 chars in `src/services/task_repository.py`
- [X] T030 [US1] Implement MenuHandler.add_task_flow() with title prompt in `src/ui/menu.py`
- [X] T031 [US1] Add empty title validation in add_task_flow() with error message in `src/ui/menu.py`
- [X] T032 [US1] Connect add_task_flow() to menu option 1 in MenuHandler.run() in `src/ui/menu.py`

**Checkpoint**: Users can add tasks with validation, see success/error feedback

---

## Phase 5: User Story 2 - List All Tasks (Priority: P1) 🎯 MVP

**Goal**: Display all tasks in a formatted rich table

**Independent Test**: Add tasks, select "List Tasks", verify table with ID/Title/Status columns and styling

### Implementation for User Story 2

- [X] T033 [US2] Implement TodoConsole.display_tasks() with rich Table in `src/ui/console.py`
- [X] T034 [US2] Add status-based styling (yellow pending, dim strikethrough completed) in display_tasks()
- [X] T035 [US2] Implement MenuHandler.list_tasks_flow() in `src/ui/menu.py`
- [X] T036 [US2] Add empty list warning in list_tasks_flow() in `src/ui/menu.py`
- [X] T037 [US2] Connect list_tasks_flow() to menu option 2 in MenuHandler.run() in `src/ui/menu.py`

**Checkpoint**: Users can view all tasks in formatted table with appropriate styling

---

## Phase 6: User Story 3 - Mark Task Complete (Priority: P2)

**Goal**: Allow users to mark pending tasks as completed

**Independent Test**: Add task, mark complete by ID, list tasks to verify status changed

### Implementation for User Story 3

- [X] T038 [US3] Implement TaskRepository.mark_complete() method in `src/services/task_repository.py`
- [X] T039 [US3] Implement MenuHandler._get_task_id_input() helper for numeric ID input in `src/ui/menu.py`
- [X] T040 [US3] Implement MenuHandler.complete_task_flow() in `src/ui/menu.py`
- [X] T041 [US3] Add not-found error handling in complete_task_flow() in `src/ui/menu.py`
- [X] T042 [US3] Add already-completed warning in complete_task_flow() in `src/ui/menu.py`
- [X] T043 [US3] Connect complete_task_flow() to menu option 3 in MenuHandler.run() in `src/ui/menu.py`

**Checkpoint**: Users can mark tasks complete with appropriate feedback for all cases

---

## Phase 7: User Story 4 - Delete Task (Priority: P2)

**Goal**: Allow users to remove tasks by ID

**Independent Test**: Add task, delete by ID, list tasks to verify removal

### Implementation for User Story 4

- [X] T044 [US4] Implement TaskRepository.delete() method in `src/services/task_repository.py`
- [X] T045 [US4] Implement MenuHandler.delete_task_flow() in `src/ui/menu.py`
- [X] T046 [US4] Add not-found error handling in delete_task_flow() in `src/ui/menu.py`
- [X] T047 [US4] Connect delete_task_flow() to menu option 4 in MenuHandler.run() in `src/ui/menu.py`

**Checkpoint**: Users can delete tasks with appropriate feedback

---

## Phase 8: Polish & Cross-Cutting Concerns

**Purpose**: Final improvements and verification

- [X] T048 [P] Add Task-ID comments to all functions in `src/models/task.py`
- [X] T049 [P] Add Task-ID comments to all functions in `src/services/task_repository.py`
- [X] T050 [P] Add Task-ID comments to all functions in `src/ui/console.py`
- [X] T051 [P] Add Task-ID comments to all functions in `src/ui/menu.py`
- [X] T052 Verify all type hints are present in all source files
- [X] T053 Run application end-to-end validation per quickstart.md

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Story 5 (Phase 3)**: Depends on Foundational - Menu shell needed for all features
- **User Story 1 (Phase 4)**: Depends on Phase 3 - Add Task needs menu integration
- **User Story 2 (Phase 5)**: Depends on Phase 4 - List needs tasks to display
- **User Story 3 (Phase 6)**: Depends on Phase 5 - Mark complete needs list to verify
- **User Story 4 (Phase 7)**: Depends on Phase 5 - Delete needs list to verify
- **Polish (Phase 8)**: Depends on all user stories being complete

### User Story Dependencies

```
Phase 1 (Setup)
    │
    ▼
Phase 2 (Foundational: Models, Repository, Console)
    │
    ▼
Phase 3 (US5: Main Menu) ─── MVP Shell
    │
    ▼
Phase 4 (US1: Add Task) ─── MVP Feature 1
    │
    ▼
Phase 5 (US2: List Tasks) ─── MVP Feature 2
    │
    ├──────────────────┐
    ▼                  ▼
Phase 6 (US3)      Phase 7 (US4)  ─── Can run in parallel
    │                  │
    └────────┬─────────┘
             ▼
        Phase 8 (Polish)
```

### Parallel Opportunities

**Within Phase 1 (Setup)**:
- T003, T004, T005, T006, T007 can all run in parallel

**Within Phase 8 (Polish)**:
- T048, T049, T050, T051 can all run in parallel

**Between Phases 6 & 7**:
- User Story 3 and User Story 4 can be worked on in parallel after Phase 5

---

## Implementation Strategy

### MVP First (Phases 1-5)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational
3. Complete Phase 3: User Story 5 (Main Menu)
4. Complete Phase 4: User Story 1 (Add Task)
5. Complete Phase 5: User Story 2 (List Tasks)
6. **STOP and VALIDATE**: Test MVP independently
7. Deploy/demo if ready - users can add and view tasks!

### Incremental Delivery

1. Setup + Foundational → Foundation ready
2. Add US5 (Menu) → App shell functional
3. Add US1 (Add) → Can add tasks
4. Add US2 (List) → Can view tasks → **MVP COMPLETE**
5. Add US3 (Complete) → Can track progress
6. Add US4 (Delete) → Full CRUD capability
7. Polish → Production ready

---

## Task Summary

| Phase | Story | Task Count | Parallel Tasks |
|-------|-------|------------|----------------|
| Setup | - | 7 | 5 |
| Foundational | - | 13 | 0 |
| US5: Menu | P1 | 8 | 0 |
| US1: Add | P1 | 4 | 0 |
| US2: List | P1 | 5 | 0 |
| US3: Complete | P2 | 6 | 0 |
| US4: Delete | P2 | 4 | 0 |
| Polish | - | 6 | 4 |
| **TOTAL** | | **53** | **9** |

---

## Notes

- All tasks follow constitution's traceability requirement (Task-ID comments)
- Tests not included (not explicitly requested in spec)
- Each phase ends with a checkpoint for validation
- MVP scope: Phases 1-5 (Setup through List Tasks)
- Phase 6 & 7 can run in parallel for faster delivery
