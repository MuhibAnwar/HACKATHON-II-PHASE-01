# Task 014: Wire Delete Task functionality in CLI

## Description
Implement the Delete Task functionality in the CLI that connects to the InMemoryTaskManager to remove a task by ID.

## File(s) to Create/Modify
- Modify: src/cli.py

## Detailed Instructions
1. In src/cli.py, use the InMemoryTaskManager to delete a task
2. Create a method/function to handle the Delete Task functionality
3. Prompt the user for the task ID
4. Validate that the ID is a valid integer, and if not, show an error message
5. Call the delete_task method on the InMemoryTaskManager instance
6. Pass the task ID to the delete_task method
7. Show a success message after the task is deleted
8. Handle exceptions when the task ID is not found
9. Include proper type hints for parameters and return values
10. Add docstrings explaining the functionality

## Success Criteria
- Delete Task functionality is implemented in CLI
- User is prompted for task ID
- ID validation is performed (integer check)
- InMemoryTaskManager's delete_task method is called correctly
- Success message is displayed after task is deleted
- Error handling is implemented for invalid ID and task not found
- Type hints are correctly applied
- Function works correctly with valid and invalid inputs

## Dependencies
- Depends on: 009-cli-menu-structure, 008-delete-task-method