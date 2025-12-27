# Task 011: Wire List Tasks functionality in CLI

## Description
Implement the List Tasks functionality in the CLI that connects to the InMemoryTaskManager to display all tasks with proper formatting and status indicators.

## File(s) to Create/Modify
- Modify: src/cli.py

## Detailed Instructions
1. In src/cli.py, use the InMemoryTaskManager to get all tasks
2. Create a method/function to handle the List Tasks functionality
3. Call the list_tasks method on the InMemoryTaskManager instance
4. Format the output to show each task with:
   - ID
   - Title
   - Description (if not empty)
   - Status indicator: [ ] for pending, [✓] for completed
5. Display a message if there are no tasks
6. Include proper type hints for parameters and return values
7. Add docstrings explaining the functionality
8. Ensure the output is user-friendly and readable

## Success Criteria
- List Tasks functionality is implemented in CLI
- All tasks are retrieved from InMemoryTaskManager
- Tasks are displayed with ID, title, description, and status indicators
- Status indicators are correct ([ ] for pending, [✓] for completed)
- Appropriate message is shown if there are no tasks
- Output is formatted in a user-friendly way
- Type hints are correctly applied
- Function works correctly with empty and non-empty task lists

## Dependencies
- Depends on: 009-cli-menu-structure, 004-list-tasks-method