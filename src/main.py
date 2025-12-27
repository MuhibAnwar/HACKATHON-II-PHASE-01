import sys
import os

# Add the project root directory to the Python path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.storage import InMemoryTaskManager
from src.cli import TodoCLI


def main():
    """
    Main entrypoint for the Todo application.
    """
    # Create the task manager
    task_manager = InMemoryTaskManager()

    # Create the CLI interface
    cli = TodoCLI(task_manager)

    # Run the CLI
    cli.run()


if __name__ == "__main__":
    main()