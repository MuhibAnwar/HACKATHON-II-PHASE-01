# Task 001: Create Task dataclass

## Description
Create the Task dataclass in src/task.py with id, title, description, and completed fields as specified in the constitution.

## File(s) to Create/Modify
- Create: src/task.py

## Detailed Instructions
1. Create a new file src/task.py
2. Import dataclass from dataclasses module
3. Define a Task class with the @dataclass decorator
4. Include the following fields:
   - id: int (auto-incrementing, required)
   - title: str (required)
   - description: str (optional, default value "")
   - completed: bool (required, default value False)
5. Add type hints as required by the constitution
6. Include a docstring explaining the purpose of the Task class

## Success Criteria
- Task class is defined as a dataclass
- All required fields are present with correct types
- Default values are set correctly for optional fields
- Type hints are included for all fields
- File can be imported without errors
- Class follows dataclass conventions

## Dependencies
- None (this is a foundational task)