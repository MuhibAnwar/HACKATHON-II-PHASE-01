# Task 004: Add list_tasks method with pretty formatting and status symbols

## Description
Add the list_tasks method to the InMemoryTaskManager class that returns all tasks with proper formatting and status indicators.

## File(s) to Create/Modify
- Modify: src/storage.py

## Detailed Instructions
1. In the InMemoryTaskManager class in src/storage.py
2. Add a list_tasks method that takes no parameters
3. Return all tasks from the internal task list
4. The method should return a list of Task objects
5. Include proper type hints for the return value
6. Add a docstring explaining the method's functionality
7. Ensure the method returns tasks in a consistent order (e.g., by ID)

## Success Criteria
- list_tasks method is implemented in InMemoryTaskManager
- Method returns a list of all Task instances
- Type hints are correctly applied
- Method returns tasks in consistent order
- Method works correctly with empty task list
- Method handles multiple tasks correctly

## Dependencies
- Depends on: 002-storage-manager