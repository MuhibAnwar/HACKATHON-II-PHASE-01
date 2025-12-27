# Todo Console Application

A simple, in-memory console-based todo application built with Python. This application allows users to manage their tasks through an interactive menu-driven interface.

## Features

- **Add Task**: Create new tasks with a required title and optional description
- **List Tasks**: View all tasks with their IDs, titles, descriptions, and completion status
- **Update Task**: Modify existing task titles or descriptions by ID
- **Mark Complete**: Toggle task completion status by ID
- **Delete Task**: Remove tasks by ID
- **Exit**: Cleanly exit the application

## Requirements

- Python 3.13+

## Project Structure

```
src/
├── __init__.py
├── main.py          # Application entry point
├── task.py          # Task dataclass definition
├── storage.py       # InMemoryTaskManager class with CRUD operations
└── cli.py           # Interactive CLI interface
```

## How to Run

1. Clone the repository:
   ```bash
   git clone https://github.com/MuhibAnwar/HACKATHON-II-PHASE-01.git
   cd HACKATHON-II-PHASE-01
   ```

2. Run the application:
   ```bash
   python src/main.py
   ```

3. Follow the on-screen menu prompts to interact with the application.

## Architecture

### Task Model
- `id`: Unique auto-incrementing integer identifier
- `title`: Required string title of the task
- `description`: Optional string description of the task
- `completed`: Boolean indicating completion status

### Storage Manager
- `InMemoryTaskManager`: Handles all task operations in memory
  - `add_task()`: Add a new task
  - `list_tasks()`: Retrieve all tasks
  - `get_task_by_id()`: Retrieve a specific task
  - `update_task()`: Update task details
  - `toggle_complete()`: Toggle completion status
  - `delete_task()`: Remove a task

### CLI Interface
- Menu-driven interface with 6 options
- Input validation and error handling
- User-friendly prompts and messages

## Design Principles

- **In-Memory Storage**: All data is stored in memory and lost upon exit
- **Modular Architecture**: Clean separation of concerns
- **Type Hints**: Full type annotation coverage
- **Error Handling**: Graceful handling of invalid inputs
- **User Experience**: Clear prompts and status indicators

## Example Usage

```
--- Todo App Menu ---
1. Add Task
2. List Tasks
3. Update Task
4. Mark Complete
5. Delete Task
6. Exit
----------------------
Enter your choice (1-6): 1
Enter task title (required): Buy groceries
Enter task description (optional, press Enter to skip): Milk, bread, eggs
Task 'Buy groceries' added successfully with ID 1
```

## Implementation Details

This application was developed following a specification-driven approach with the following characteristics:

- Pure Python implementation with standard library only
- Dataclass-based model for tasks
- In-memory storage without persistence
- Interactive command-line interface
- Comprehensive error handling and input validation
- Clean, modular code structure

## Testing

The application functionality has been verified with a test script that confirms all operations work correctly:

- Add, List, Update, Mark Complete, Delete, and Exit operations
- Input validation and error handling
- Task lifecycle management