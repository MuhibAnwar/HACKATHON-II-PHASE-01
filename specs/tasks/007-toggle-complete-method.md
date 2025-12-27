# Task 007: Add toggle_complete method

## Description
Add the toggle_complete method to the InMemoryTaskManager class that toggles the completion status of a task by its ID.

## File(s) to Create/Modify
- Modify: src/storage.py

## Detailed Instructions
1. In the InMemoryTaskManager class in src/storage.py
2. Add a toggle_complete method that takes task_id (int) as a parameter
3. Use the get_task_by_id method to find the task
4. Toggle the 'completed' attribute of the task (False becomes True, True becomes False)
5. Return the updated Task instance
6. Include proper type hints for parameter and return value
7. Add a docstring explaining the method's functionality

## Success Criteria
- toggle_complete method is implemented in InMemoryTaskManager
- Method accepts task_id parameter as integer
- Method correctly toggles the completed status of the task
- Method raises ValueError if task ID not found
- Method returns the updated Task instance
- Type hints are correctly applied
- Method correctly toggles between True and False

## Dependencies
- Depends on: 005-get-task-helper