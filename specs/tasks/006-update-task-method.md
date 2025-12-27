# Task 006: Add update_task method

## Description
Add the update_task method to the InMemoryTaskManager class that updates a task's title and description by its ID.

## File(s) to Create/Modify
- Modify: src/storage.py

## Detailed Instructions
1. In the InMemoryTaskManager class in src/storage.py
2. Add an update_task method that takes task_id (int), title (str), and description (str) as parameters
3. The title and description parameters should be optional with default values of None
4. Use the get_task_by_id method to find the task
5. Update the task's title if a new title is provided
6. Update the task's description if a new description is provided
7. Return the updated Task instance
8. Include proper type hints for parameters and return value
9. Add a docstring explaining the method's functionality
10. Handle the case where neither title nor description is provided

## Success Criteria
- update_task method is implemented in InMemoryTaskManager
- Method accepts task_id, title (optional), and description (optional) parameters
- Method correctly updates title when provided
- Method correctly updates description when provided
- Method raises ValueError if task ID not found
- Method returns the updated Task instance
- Type hints are correctly applied
- Method handles None values appropriately

## Dependencies
- Depends on: 005-get-task-helper