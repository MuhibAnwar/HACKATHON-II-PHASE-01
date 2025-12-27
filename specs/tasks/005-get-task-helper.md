# Task 005: Add get_task_by_id helper with error handling

## Description
Add the get_task_by_id method to the InMemoryTaskManager class that retrieves a task by its ID with proper error handling.

## File(s) to Create/Modify
- Modify: src/storage.py

## Detailed Instructions
1. In the InMemoryTaskManager class in src/storage.py
2. Add a get_task_by_id method that takes task_id (int) as a parameter
3. Search through the internal task list to find a task with matching ID
4. If found, return the Task instance
5. If not found, raise a ValueError with an appropriate message like "Task with ID {task_id} not found"
6. Include proper type hints for parameter and return value
7. Add a docstring explaining the method's functionality
8. Consider using a helper function or loop to find the task efficiently

## Success Criteria
- get_task_by_id method is implemented in InMemoryTaskManager
- Method accepts task_id parameter as integer
- Method correctly returns Task instance when found
- Method raises ValueError with appropriate message when not found
- Type hints are correctly applied
- Method handles edge cases like empty list correctly

## Dependencies
- Depends on: 002-storage-manager