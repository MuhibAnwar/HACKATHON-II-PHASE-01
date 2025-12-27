# Task 015: Add clean exit option to CLI

## Description
Implement the Exit functionality in the CLI that allows the user to exit the application cleanly.

## File(s) to Create/Modify
- Modify: src/cli.py

## Detailed Instructions
1. In src/cli.py, update the main menu loop to handle the exit option (option 6)
2. When option 6 is selected, exit the loop and terminate the program cleanly
3. Use sys.exit() or a similar mechanism to terminate the application
4. Ensure the exit is graceful and doesn't leave any resources open
5. Consider adding a confirmation message before exiting if desired
6. Include proper type hints for parameters and return values
7. Add docstrings explaining the functionality

## Success Criteria
- Exit functionality is implemented in CLI
- Selecting option 6 exits the application cleanly
- No errors occur during exit
- Application terminates gracefully
- Type hints are correctly applied
- Function works as expected

## Dependencies
- Depends on: 009-cli-menu-structure