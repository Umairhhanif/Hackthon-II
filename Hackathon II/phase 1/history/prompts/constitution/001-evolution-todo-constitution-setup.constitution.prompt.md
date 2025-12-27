---
id: 001
title: Evolution Todo Constitution Setup
stage: constitution
date: 2025-12-27
surface: agent
model: claude-opus-4-5-20251101
feature: none
branch: master
user: system
command: /sp.constitution
labels: ["constitution", "phase-1", "sdd", "setup"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
  - .specify/memory/constitution.md
  - .claude/skills/spec-writing-expert.md
  - .claude/skills/python-core-standards.md
  - .claude/skills/rich-ui-design.md
tests:
  - N/A (constitution setup)
---

## Prompt

# CONSTITUTION: THE EVOLUTION OF TODO (PHASE I)

## 1. Project Vision & Philosophy
This project is an **In-Memory Console Application** built to master **Spec-Driven Development (SDD)**.
* **Principle 1 (Spec-First):** No line of code is written unless it maps directly to a specified Requirement and Task.
* **Principle 2 (Agentic Workflow):** The "Main Agent" orchestrates the Architect, Developer, and Designer subagents. They must adhere to their specific roles defined in `AGENTS.md`.
* **Principle 3 (Simplicity):** Phase I focuses on core logic and CLI experience without persistent databases.

## 2. Technology Stack Constraints
All implementations must strictly adhere to the following stack:
* **Language:** Python 3.13+
* **Package Manager:** UV
* **UI Library:** `rich` (For advanced CLI formatting & tables).
* **Testing:** `pytest` (Optional but recommended).
* **AI Ops:** Claude Code + Spec-Kit Plus.

## 3. Architecture & Data Flow (Phase I Specific)
* **Storage Strategy:** STRICTLY **In-Memory** using Python Lists/Dictionaries.
    * *Constraint:* Do NOT implement SQL, SQLite, JSON file storage, or Neon DB in this phase. Data is volatile and clears on exit.
* **Design Pattern:** Repository Pattern.
    * Use a `TaskRepository` class to manage the list operations (Add, Delete, Update).
    * Decouple the "Business Logic" from the "Presentation Layer" (CLI).

## 4. Coding Standards (The "Law")
* **Traceability:** Every function, class, or method MUST have a docstring referencing its specific **Task ID** from `speckit.tasks` (e.g., `# Implements Task-005`).
* **Type Safety:** All Python functions must use strict type hinting (e.g., `def add(self, title: str) -> Task:`).
* **Structure:**
    * Entry point: `main.py`
    * Source code: `/src` folder.
    * UI components: `/src/ui`
    * Models: `/src/models`

## 5. UI/UX Guidelines (Designer Mandate)
* **Library Usage:** Use `rich.console` and `rich.table` for all outputs. Avoid standard `print()` where possible.
* **Interactivity:** The app must run in a continuous loop (Main Menu) until the user explicitly chooses "Exit".
* **Feedback:** Provide clear success (Green) and error (Red) feedback messages using the guidelines in `@.claude/skills/rich-ui.md`.

## 6. Development Workflow (Strict Order)
1.  **Specify:** Update `@specs/features/*.md`.
2.  **Plan:** Update `@specs/architecture.md`.
3.  **Task:** Generate atomic tasks in `speckit.tasks`.
4.  **Implement:** Generate code via `speckit_implement`.

## Response snapshot

Created project constitution v1.0.0 for "The Evolution of Todo (Phase I)":

1. Defined 3 core principles: Spec-First, Agentic Workflow, Simplicity
2. Established technology stack: Python 3.13+, UV, rich, pytest
3. Set architecture constraints: In-memory storage only, Repository Pattern
4. Defined coding standards: Traceability via Task IDs, Type hinting, Project structure
5. Created UI/UX guidelines: rich library usage, continuous loop, color-coded feedback
6. Established development workflow: Specify → Plan → Task → Implement

Also created 3 skill files:
- spec-writing-expert.md (Architect)
- python-core-standards.md (Developer)
- rich-ui-design.md (Designer)

## Outcome

- ✅ Impact: Major - Initial constitution establishes all project governance
- 🧪 Tests: N/A (constitution setup)
- 📁 Files: 4 files created/modified
- 🔁 Next prompts: Feature specification, project setup, first implementation
- 🧠 Reflection: Constitution successfully captures Phase I constraints and SDD workflow

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): N/A
- Prompt variant (if applicable): Standard constitution setup
- Next experiment (smallest change to try): Test workflow with first feature spec
