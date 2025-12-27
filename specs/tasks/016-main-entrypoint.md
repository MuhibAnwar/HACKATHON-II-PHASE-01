# Task 016: Create main.py entrypoint

## Description
Create the main.py entrypoint that initializes the InMemoryTaskManager and runs the CLI.

## File(s) to Create/Modify
- Create: src/main.py

## Detailed Instructions
1. Create a new file src/main.py
2. Import the CLI class/functionality from src.cli
3. Import the InMemoryTaskManager from src.storage
4. Create an instance of InMemoryTaskManager
5. Create an instance of CLI, passing the task manager instance if needed
6. Implement the main execution block: if __name__ == "__main__":
7. Inside the main block, call the method to run the CLI
8. Include proper type hints where applicable
9. Add docstrings explaining the purpose of the file and main function
10. Make sure the file structure follows the constitution requirements

## Success Criteria
- main.py file is created with proper structure
- InMemoryTaskManager instance is created
- CLI is initialized and run
- The if __name__ == "__main__": block is implemented correctly
- File can be executed without errors
- Type hints are included where appropriate
- Application starts the CLI interface when run

## Dependencies
- Depends on: 002-storage-manager, 009-cli-menu-structure