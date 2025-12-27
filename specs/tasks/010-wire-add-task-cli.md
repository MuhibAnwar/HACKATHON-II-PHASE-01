# Task 010: Wire Add Task functionality in CLI

## Description
Implement the Add Task functionality in the CLI that connects to the InMemoryTaskManager to add new tasks.

## File(s) to Create/Modify
- Modify: src/cli.py

## Detailed Instructions
1. In src/cli.py, import the InMemoryTaskManager from src.storage and Task from src.task
2. Create a method/function to handle the Add Task functionality
3. Prompt the user for the task title (required)
4. Validate that the title is not empty, and if it is, show an error message and return to the menu
5. Prompt the user for the task description (optional)
6. Call the add_task method on the InMemoryTaskManager instance
7. Pass the title and description to the add_task method
8. Show a success message after the task is added
9. Handle any potential exceptions appropriately
10. Include proper type hints for parameters and return values
11. Add docstrings explaining the functionality

## Success Criteria
- Add Task functionality is implemented in CLI
- User is prompted for title and optional description
- Title validation is performed (non-empty check)
- InMemoryTaskManager's add_task method is called correctly
- Success message is displayed after task is added
- Error handling is implemented for validation
- Type hints are correctly applied
- Function works correctly with valid and invalid inputs

## Dependencies
- Depends on: 009-cli-menu-structure, 003-add-task-method