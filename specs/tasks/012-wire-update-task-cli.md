# Task 012: Wire Update Task functionality in CLI

## Description
Implement the Update Task functionality in the CLI that connects to the InMemoryTaskManager to update task details by ID.

## File(s) to Create/Modify
- Modify: src/cli.py

## Detailed Instructions
1. In src/cli.py, use the InMemoryTaskManager to update a task
2. Create a method/function to handle the Update Task functionality
3. Prompt the user for the task ID
4. Validate that the ID is a valid integer, and if not, show an error message
5. Prompt the user for the new title (optional - allow empty input)
6. Prompt the user for the new description (optional - allow empty input)
7. Call the update_task method on the InMemoryTaskManager instance
8. Pass the task ID and new title/description to the update_task method
9. Show a success message after the task is updated
10. Handle exceptions when the task ID is not found
11. Include proper type hints for parameters and return values
12. Add docstrings explaining the functionality

## Success Criteria
- Update Task functionality is implemented in CLI
- User is prompted for task ID, new title, and new description
- ID validation is performed (integer check)
- InMemoryTaskManager's update_task method is called correctly
- Success message is displayed after task is updated
- Error handling is implemented for invalid ID and task not found
- Type hints are correctly applied
- Function works correctly with valid and invalid inputs

## Dependencies
- Depends on: 009-cli-menu-structure, 006-update-task-method