# Quickstart Guide: Basic In-Memory Todo Console App (Phase I)

## Prerequisites
- Python 3.13+ installed
- UV package manager (optional, for dependency management)

## Setup
1. Clone the repository
2. Navigate to the project directory
3. (Optional) Run `uv sync` to install dependencies (though this project uses only stdlib)

## Running the Application
To start the todo console application:
```bash
python src/main.py
```

## Using the Application
1. The application will display a numbered menu with options:
   - 1. Add Task
   - 2. List Tasks
   - 3. Update Task
   - 4. Mark Complete
   - 5. Delete Task
   - 6. Exit

2. Enter the number of the option you wish to perform
3. Follow the prompts to complete your action
4. The application will return to the main menu after each operation
5. Select option 6 to exit the application cleanly

## Example Usage
- To add a task: Select option 1, enter a title and optional description
- To view tasks: Select option 2 to see all tasks with their status indicators
- To update a task: Select option 3, enter the task ID and new details
- To mark complete: Select option 4 and enter the task ID
- To delete a task: Select option 5 and enter the task ID

## Important Notes
- All data is stored in memory and will be lost when the application exits
- Task IDs are auto-incrementing integers starting from 1
- Status is indicated by [ ] for pending and [✓] for completed tasks
- The application validates inputs and provides user-friendly error messages