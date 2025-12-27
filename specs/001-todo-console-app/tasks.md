---

description: "Task list for Basic In-Memory Todo Console App"
---

# Tasks: Basic In-Memory Todo Console App

**Input**: Design documents from `/specs/001-todo-console-app/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: The examples below include test tasks. Tests are OPTIONAL - only include them if explicitly requested in the feature specification.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- **Web app**: `backend/src/`, `frontend/src/`
- **Mobile**: `api/src/`, `ios/src/` or `android/src/`
- Paths shown below assume single project - adjust based on plan.md structure

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [x] T001 Create project structure per implementation plan
- [x] T002 Initialize Python project with basic configuration
- [x] T003 [P] Create src directory structure (task.py, storage.py, cli.py, main.py)

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [x] T004 Create Task dataclass in src/task.py with id, title, description, completed fields
- [x] T005 Create InMemoryTaskManager class in src/storage.py with basic storage structure
- [x] T006 [P] Create CLI menu structure in src/cli.py with placeholder methods
- [x] T007 Create main entrypoint in src/main.py with run_cli() function
- [x] T008 [P] Add type hints to all modules as required by constitution

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Add Task (Priority: P1) 🎯 MVP

**Goal**: User can add a task with title and optional description so they remember what to do

**Independent Test**: User can start the application, select the "Add Task" option, enter a valid title with optional description, and see the task appear in the task list.

### Implementation for User Story 1

- [x] T009 [P] [US1] Implement Task creation with auto-incrementing ID in src/task.py
- [x] T010 [US1] Implement add_task method in InMemoryTaskManager class in src/storage.py
- [x] T011 [US1] Implement add_task CLI functionality in src/cli.py
- [x] T012 [US1] Add input validation for non-empty title in src/cli.py
- [x] T013 [US1] Add error handling for empty title in src/cli.py

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - View Tasks (Priority: P2)

**Goal**: User can view all tasks with IDs and completion status so they can see what needs to be done

**Independent Test**: User can start the application, select the "View Tasks" option, and see a list of all tasks with their IDs, titles, descriptions, and completion status indicators.

### Implementation for User Story 2

- [x] T014 [P] [US2] Implement list_tasks method in InMemoryTaskManager class in src/storage.py
- [x] T015 [US2] Implement view_tasks CLI functionality in src/cli.py
- [x] T016 [US2] Add proper display formatting with status indicators ([ ] / [✓]) in src/cli.py
- [x] T017 [US2] Handle case when no tasks exist in src/cli.py

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Update Task (Priority: P3)

**Goal**: User can update a task's title or description by ID so they can modify task details as needed

**Independent Test**: User can start the application, select the "Update Task" option, enter a valid task ID and new details, and see the task updated.

### Implementation for User Story 3

- [x] T018 [P] [US3] Implement get_task_by_id method in InMemoryTaskManager class in src/storage.py
- [x] T019 [US3] Implement update_task method in InMemoryTaskManager class in src/storage.py
- [x] T020 [US3] Implement update_task CLI functionality in src/cli.py
- [x] T021 [US3] Add validation for valid task ID in src/cli.py
- [x] T022 [US3] Add error handling for invalid task ID in src/cli.py

**Checkpoint**: All user stories should now be independently functional

---

## Phase 6: User Story 4 - Mark Complete (Priority: P4)

**Goal**: User can mark a task complete or incomplete by ID so they can track their progress

**Independent Test**: User can start the application, select the "Mark Complete" option, enter a valid task ID, and see the task's completion status toggled.

### Implementation for User Story 4

- [x] T023 [P] [US4] Implement toggle_complete method in InMemoryTaskManager class in src/storage.py
- [x] T024 [US4] Implement mark_complete CLI functionality in src/cli.py
- [x] T025 [US4] Add validation for valid task ID in src/cli.py
- [x] T026 [US4] Add error handling for invalid task ID in src/cli.py

**Checkpoint**: All user stories should now be independently functional

---

## Phase 7: User Story 5 - Delete Task (Priority: P5)

**Goal**: User can delete a task by ID so they can remove tasks they no longer need

**Independent Test**: User can start the application, select the "Delete Task" option, enter a valid task ID, and see the task removed from the list.

### Implementation for User Story 5

- [x] T027 [P] [US5] Implement delete_task method in InMemoryTaskManager class in src/storage.py
- [x] T028 [US5] Implement delete_task CLI functionality in src/cli.py
- [x] T029 [US5] Add validation for valid task ID in src/cli.py
- [x] T030 [US5] Add error handling for invalid task ID in src/cli.py

**Checkpoint**: All user stories should now be independently functional

---

## Phase 8: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [x] T031 [P] Add comprehensive error handling across all modules
- [x] T032 [P] Add input validation for all user inputs
- [x] T033 [P] Improve user interface and prompts in src/cli.py
- [x] T034 [P] Add documentation and docstrings to all functions/classes
- [x] T035 [P] Implement main menu loop with all 6 options in src/cli.py
- [x] T036 [P] Add clean exit functionality in src/cli.py
- [x] T037 [P] Run quickstart.md validation to ensure all functionality works

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3)
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1 but should be independently testable
- **User Story 3 (P3)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable
- **User Story 4 (P4)**: Can start after Foundational (Phase 2) - May integrate with US1/US2/US3 but should be independently testable
- **User Story 5 (P5)**: Can start after Foundational (Phase 2) - May integrate with other stories but should be independently testable

### Within Each User Story

- Models before services
- Services before endpoints/cli
- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- Models within a story marked [P] can run in parallel
- Different user stories can be worked on in parallel by different team members

---

## Parallel Example: User Story 1

```bash
# Launch all tasks for User Story 1 together:
Task: "Implement Task creation with auto-incrementing ID in src/task.py"
Task: "Implement add_task method in InMemoryTaskManager class in src/storage.py"
Task: "Implement add_task CLI functionality in src/cli.py"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: Test User Story 1 independently
5. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deploy/Demo (MVP!)
3. Add User Story 2 → Test independently → Deploy/Demo
4. Add User Story 3 → Test independently → Deploy/Demo
5. Add User Story 4 → Test independently → Deploy/Demo
6. Add User Story 5 → Test independently → Deploy/Demo
7. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 3
   - Developer D: User Story 4
   - Developer E: User Story 5
3. Stories complete and integrate independently

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence