# Task 013: Wire Toggle Complete functionality in CLI

## Description
Implement the Mark Complete functionality in the CLI that connects to the InMemoryTaskManager to toggle the completion status of a task by ID.

## File(s) to Create/Modify
- Modify: src/cli.py

## Detailed Instructions
1. In src/cli.py, use the InMemoryTaskManager to toggle task completion status
2. Create a method/function to handle the Mark Complete functionality
3. Prompt the user for the task ID
4. Validate that the ID is a valid integer, and if not, show an error message
5. Call the toggle_complete method on the InMemoryTaskManager instance
6. Pass the task ID to the toggle_complete method
7. Show a success message after the task status is toggled
8. Handle exceptions when the task ID is not found
9. Include proper type hints for parameters and return values
10. Add docstrings explaining the functionality

## Success Criteria
- Toggle Complete functionality is implemented in CLI
- User is prompted for task ID
- ID validation is performed (integer check)
- InMemoryTaskManager's toggle_complete method is called correctly
- Success message is displayed after task status is toggled
- Error handling is implemented for invalid ID and task not found
- Type hints are correctly applied
- Function works correctly with valid and invalid inputs

## Dependencies
- Depends on: 009-cli-menu-structure, 007-toggle-complete-method