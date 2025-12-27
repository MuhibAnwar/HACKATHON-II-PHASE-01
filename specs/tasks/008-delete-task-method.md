# Task 008: Add delete_task method

## Description
Add the delete_task method to the InMemoryTaskManager class that removes a task by its ID.

## File(s) to Create/Modify
- Modify: src/storage.py

## Detailed Instructions
1. In the InMemoryTaskManager class in src/storage.py
2. Add a delete_task method that takes task_id (int) as a parameter
3. Find the task with the given ID in the internal task list
4. Remove the task from the list
5. Return the deleted Task instance
6. If no task with the given ID is found, raise a ValueError with an appropriate message
7. Include proper type hints for parameter and return value
8. Add a docstring explaining the method's functionality

## Success Criteria
- delete_task method is implemented in InMemoryTaskManager
- Method accepts task_id parameter as integer
- Method correctly removes the task from the internal list
- Method raises ValueError if task ID not found
- Method returns the deleted Task instance
- Type hints are correctly applied
- Internal task list is properly updated after deletion

## Dependencies
- Depends on: 002-storage-manager