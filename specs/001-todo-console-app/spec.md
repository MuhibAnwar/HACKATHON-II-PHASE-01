# Spec: Basic Todo Console App (Phase I)

**Feature Branch**: `001-todo-console-app`
**Created**: 2025-01-10
**Status**: Draft
**Input**: User description: "Create the primary feature specification for Hackathon II Phase I: In-Memory Python Console Todo App. This spec must be stored in specs/features/task-crud.md (or specs/001-basic-todo-console.md) and will drive all code generation. It MUST strictly follow the constitution previously established. Reference it throughout. Project Context Recap: - Phase I only: In-memory storage (no files, no database). Data lost on exit. - Exactly 5 Basic Level Features: 1. Add Task – title (required), description (optional) 2. List/View Tasks – show all with auto-incrementing ID, status indicator ([ ] pending, [✓] completed), title, description 3. Update Task – modify title/description by ID 4. Delete Task – remove by ID 5. Mark as Complete – toggle completion status by ID - Console-based CLI with interactive menu loop - No manual coding: This spec must be refined until Claude Code generates perfect implementation Detailed Requirements from Constitution & Hackathon: - Use Python 3.13+, UV for project (minimal deps: only stdlib + typing/dataclasses) - Task model: dataclass with id: int (auto-increment), title: str, description: str, completed: bool - In-memory storage: single global list[Task] (or manager class) - Modular structure: - src/task.py → Task dataclass - src/storage.py → InMemoryTaskManager (add, list, get, update, delete, toggle_complete) - src/cli.py → CLI menu loop, input handling, pretty printing - src/main.py → entrypoint (if __name__ == "__main__": run_cli()) - Input validation: non-empty title, valid integer IDs, handle invalid ID gracefully ("Task not found") - User-friendly output: numbered list, status symbols, clear prompts - Main menu options: 1. Add, 2. List, 3. Update, 4. Complete, 5. Delete, 6. Exit - Clean exit on choice 6 - Error handling: no crashes, informative messages Spec Structure (Generate in Markdown): # Spec: Basic Todo Console App (Phase I) ## Overview Brief description of purpose and scope. ## User Stories (Must be testable) - As a user, I can add a task with title and optional description so I remember what to do - As a user, I can view all tasks with IDs and completion status - As a user, I can update a task's title or description by ID - As a user, I can mark a task complete or incomplete by ID - As a user, I can delete a task by ID ## Functional Requirements Detailed step-by-step behavior for each feature. ## Non-Functional Requirements - Performance: Instant operations (in-memory) - Usability: Clear prompts, no confusing errors - Code: 100% type hints, PEP8, modular, no globals except task manager instance ## Acceptance Criteria - Running `python src/main.py` starts interactive menu - All 5 operations work end-to-end - IDs are unique and incrementing - Status shown correctly ([ ] / [✓]) - Invalid inputs handled gracefully - App exits cleanly ## Implementation Constraints - Stdlib only + typing/dataclasses - No persistence - Follow exact folder structure in constitution Generate this spec precisely and completely. Make it detailed enough that, when passed to Claude Code with "implement this spec", it produces working, clean code on first or second try. Use @constitution to reference if needed. Output ONLY the full markdown spec content ready to save."

## Overview

This specification defines a console-based todo application that runs in memory without persistence. The application allows users to manage their tasks through a simple menu-driven interface. All data is lost upon application exit, as required by the hackathon Phase I constraints. The application follows the modular structure mandated by the constitution and uses only standard library components with typing annotations.

## User Scenarios & Testing *(mandatory)*

<!--
  IMPORTANT: User stories should be PRIORITIZED as user journeys ordered by importance.
  Each user story/journey must be INDEPENDENTLY TESTABLE - meaning if you implement just ONE of them,
  you should still have a viable MVP (Minimum Viable Product) that delivers value.

  Assign priorities (P1, P2, P3, etc.) to each story, where P1 is the most critical.
  Think of each story as a standalone slice of functionality that can be:
  - Developed independently
  - Tested independently
  - Deployed independently
  - Demonstrated to users independently
-->

### User Story 1 - Add Task (Priority: P1)

As a user, I can add a task with title and optional description so I remember what to do.

**Why this priority**: This is the core functionality that enables the entire purpose of the application - creating tasks to remember.

**Independent Test**: User can start the application, select the "Add Task" option, enter a valid title with optional description, and see the task appear in the task list.

**Acceptance Scenarios**:

1. **Given** user is at the main menu, **When** user selects "Add Task" and enters a valid title with optional description, **Then** a new task is created with an auto-incrementing ID and status "pending"
2. **Given** user is at the main menu, **When** user selects "Add Task" and enters only a title (no description), **Then** a new task is created with an auto-incrementing ID, empty description, and status "pending"
3. **Given** user is at the main menu, **When** user selects "Add Task" and enters an empty title, **Then** an error message is shown and no task is created

---

### User Story 2 - View Tasks (Priority: P2)

As a user, I can view all tasks with IDs and completion status so I can see what needs to be done.

**Why this priority**: This is essential for users to see their tasks and track their progress.

**Independent Test**: User can start the application, select the "View Tasks" option, and see a list of all tasks with their IDs, titles, descriptions, and completion status indicators.

**Acceptance Scenarios**:

1. **Given** user has added one or more tasks, **When** user selects "View Tasks", **Then** all tasks are displayed with their auto-incrementing IDs, titles, descriptions, and status indicators ([ ] for pending, [✓] for completed)
2. **Given** user has no tasks, **When** user selects "View Tasks", **Then** a message is displayed indicating there are no tasks
3. **Given** user has tasks with different completion statuses, **When** user selects "View Tasks", **Then** the appropriate status indicators ([ ] or [✓]) are shown for each task

---

### User Story 3 - Update Task (Priority: P3)

As a user, I can update a task's title or description by ID so I can modify task details as needed.

**Why this priority**: Allows users to modify existing tasks without deleting and recreating them.

**Independent Test**: User can start the application, select the "Update Task" option, enter a valid task ID and new details, and see the task updated.

**Acceptance Scenarios**:

1. **Given** user has added tasks, **When** user selects "Update Task", enters a valid task ID and new title/description, **Then** the task is updated with the new information
2. **Given** user has added tasks, **When** user selects "Update Task" and enters an invalid task ID, **Then** an error message is shown and no task is modified
3. **Given** user has added tasks, **When** user selects "Update Task", enters a valid task ID but empty title, **Then** an error message is shown and no task is modified

---

### User Story 4 - Mark Complete (Priority: P4)

As a user, I can mark a task complete or incomplete by ID so I can track my progress.

**Why this priority**: Essential functionality for tracking task completion status.

**Independent Test**: User can start the application, select the "Mark Complete" option, enter a valid task ID, and see the task's completion status toggled.

**Acceptance Scenarios**:

1. **Given** user has added tasks, **When** user selects "Mark Complete", enters a valid task ID of a pending task, **Then** the task's status changes to completed ([✓])
2. **Given** user has added tasks with completed status, **When** user selects "Mark Complete", enters a valid task ID of a completed task, **Then** the task's status changes to pending ([ ])
3. **Given** user has added tasks, **When** user selects "Mark Complete" and enters an invalid task ID, **Then** an error message is shown and no task status is changed

---

### User Story 5 - Delete Task (Priority: P5)

As a user, I can delete a task by ID so I can remove tasks I no longer need.

**Why this priority**: Allows users to remove tasks that are no longer relevant.

**Independent Test**: User can start the application, select the "Delete Task" option, enter a valid task ID, and see the task removed from the list.

**Acceptance Scenarios**:

1. **Given** user has added tasks, **When** user selects "Delete Task" and enters a valid task ID, **Then** the task is removed from the list
2. **Given** user has added tasks, **When** user selects "Delete Task" and enters an invalid task ID, **Then** an error message is shown and no task is removed
3. **Given** user has deleted a task, **When** user views the task list, **Then** the deleted task does not appear in the list

---

### Edge Cases

- What happens when the user enters non-numeric input when a numeric ID is expected?
- How does system handle invalid menu choices?
- What happens when a user tries to update/delete/mark complete a task after it has been deleted by another operation?
- How does the system handle very long titles or descriptions?

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: System MUST provide an interactive console menu with options to Add, List, Update, Delete, and Mark Complete tasks
- **FR-002**: System MUST allow users to add a task with a required title and optional description
- **FR-003**: System MUST assign auto-incrementing integer IDs to tasks when they are created
- **FR-004**: System MUST display all tasks with their ID, title, description, and completion status ([ ] pending, [✓] completed)
- **FR-005**: System MUST allow users to update a task's title or description by providing the task ID
- **FR-006**: System MUST allow users to mark a task as complete or incomplete by providing the task ID
- **FR-007**: System MUST allow users to delete a task by providing the task ID
- **FR-008**: System MUST validate that task titles are not empty when adding or updating tasks
- **FR-009**: System MUST validate that task IDs are valid integers when updating, completing, or deleting tasks
- **FR-010**: System MUST display appropriate error messages when invalid inputs are provided
- **FR-011**: System MUST handle requests for non-existent task IDs gracefully with informative error messages
- **FR-012**: System MUST provide an option to exit the application cleanly from the main menu

### Non-Functional Requirements

- **NFR-001**: Performance: All operations MUST be instant since data is stored in-memory
- **NFR-002**: Usability: System MUST provide clear prompts and error messages without confusing the user
- **NFR-003**: Code Quality: System MUST use 100% type hints, follow PEP8 standards, and implement modular design
- **NFR-004**: Code Quality: System MUST follow the exact folder structure mandated by the constitution
- **NFR-005**: Error Handling: System MUST handle all errors gracefully without crashing
- **NFR-006**: Input Validation: System MUST validate all user inputs according to the specified requirements

### Key Entities *(include if feature involves data)*

- **Task**: The core entity representing a todo item with id (int, auto-incrementing), title (str, required), description (str, optional), and completed (bool, default false)

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: Users can start the application with `python src/main.py` and access the interactive menu within 5 seconds
- **SC-002**: All 5 core operations (Add, List, Update, Delete, Mark Complete) work end-to-end without crashes
- **SC-003**: Task IDs are unique and increment sequentially (1, 2, 3, etc.) for each new task
- **SC-004**: Task completion status is correctly displayed with [ ] for pending and [✓] for completed tasks
- **SC-005**: Invalid inputs (empty titles, invalid IDs) are handled gracefully with user-friendly error messages
- **SC-006**: The application exits cleanly when the user selects the exit option
- **SC-007**: All user inputs are validated according to specified requirements (non-empty titles, valid IDs)