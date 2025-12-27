# Task 002: Implement InMemoryTaskManager class

## Description
Implement the InMemoryTaskManager class in src/storage.py with basic structure and list storage for tasks.

## File(s) to Create/Modify
- Create: src/storage.py

## Detailed Instructions
1. Create a new file src/storage.py
2. Import the Task class from src.task
3. Import List from typing module
4. Define an InMemoryTaskManager class
5. In the __init__ method, initialize an empty list to store tasks
6. Add a method to get the next available ID (auto-incrementing starting from 1)
7. Include type hints for all methods and parameters
8. Add docstrings explaining the purpose of the class and methods

## Success Criteria
- InMemoryTaskManager class is defined
- Storage for tasks is initialized properly (empty list)
- Method to get next ID is implemented correctly
- Type hints are included for all methods and parameters
- File can be imported without errors
- Class follows modular design principles

## Dependencies
- Depends on: 001-task-dataclass