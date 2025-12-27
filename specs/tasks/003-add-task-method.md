# Task 003: Add add_task method to InMemoryTaskManager

## Description
Add the add_task method to the InMemoryTaskManager class that creates a new task with auto-incrementing ID and pending status.

## File(s) to Create/Modify
- Modify: src/storage.py

## Detailed Instructions
1. In the InMemoryTaskManager class in src/storage.py
2. Add an add_task method that takes title (str) and description (str) as parameters
3. The description parameter should have a default value of empty string
4. Generate an auto-incrementing ID for the new task
5. Create a new Task instance with the generated ID, provided title, description, and completed=False
6. Add the new task to the internal task list
7. Return the created Task instance
8. Include proper type hints for parameters and return value
9. Add a docstring explaining the method's functionality

## Success Criteria
- add_task method is implemented in InMemoryTaskManager
- Method accepts title (required) and description (optional) parameters
- Auto-incrementing ID is correctly generated
- New Task instance is created with proper values
- Task is added to the internal list
- Method returns the created Task instance
- Type hints are correctly applied
- Method handles empty description properly

## Dependencies
- Depends on: 002-storage-manager