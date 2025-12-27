from typing import Optional
import sys
from .storage import InMemoryTaskManager
from .task import Task


class TodoCLI:
    """
    Command-line interface for the todo application.
    """
    
    def __init__(self, task_manager: InMemoryTaskManager):
        """
        Initializes the CLI with a task manager.
        
        Args:
            task_manager: The task manager to use for task operations.
        """
        self.task_manager = task_manager

    def display_menu(self):
        """
        Displays the main menu options.
        """
        print("\n--- Todo App Menu ---")
        print("1. Add Task")
        print("2. List Tasks")
        print("3. Update Task")
        print("4. Mark Complete")
        print("5. Delete Task")
        print("6. Exit")
        print("----------------------")

    def get_user_choice(self) -> int:
        """
        Prompts the user for their menu choice and validates it.
        
        Returns:
            The user's menu choice as an integer.
        """
        while True:
            try:
                choice = int(input("Enter your choice (1-6): "))
                if 1 <= choice <= 6:
                    return choice
                else:
                    print("Please enter a number between 1 and 6.")
            except ValueError:
                print("Please enter a valid number.")

    def run(self):
        """
        Main loop to run the CLI application.
        """
        while True:
            self.display_menu()
            choice = self.get_user_choice()

            if choice == 1:
                self.handle_add_task()
            elif choice == 2:
                self.handle_list_tasks()
            elif choice == 3:
                self.handle_update_task()
            elif choice == 4:
                self.handle_mark_complete()
            elif choice == 5:
                self.handle_delete_task()
            elif choice == 6:
                print("Exiting...")
                sys.exit(0)

    def handle_add_task(self):
        """
        Handles the Add Task functionality.
        """
        title = input("Enter task title (required): ").strip()

        if not title:
            print("Error: Title cannot be empty.")
            return

        description = input("Enter task description (optional, press Enter to skip): ").strip()

        try:
            task = self.task_manager.add_task(title, description)
            print(f"Task '{task.title}' added successfully with ID {task.id}")
        except Exception as e:
            print(f"Error adding task: {e}")

    def handle_list_tasks(self):
        """
        Handles the List Tasks functionality.
        """
        tasks = self.task_manager.list_tasks()

        if not tasks:
            print("No tasks found.")
            return

        print("\n--- Task List ---")
        for task in tasks:
            status = "[✓]" if task.completed else "[ ]"
            print(f"{task.id}. {status} {task.title}")
            if task.description:
                print(f"    Description: {task.description}")
        print("------------------")

    def handle_update_task(self):
        """
        Handles the Update Task functionality.
        """
        try:
            task_id_input = input("Enter task ID to update: ").strip()
            task_id = int(task_id_input)
        except ValueError:
            print("Error: Task ID must be a valid integer.")
            return

        # Get current task to show current values
        try:
            current_task = self.task_manager.get_task_by_id(task_id)
        except ValueError as e:
            print(f"Error: {e}")
            return

        # Get new title (keep current if empty input)
        new_title_input = input(f"Enter new title (current: '{current_task.title}', press Enter to keep current): ").strip()
        new_title = new_title_input if new_title_input else None

        # Get new description (keep current if empty input)
        new_description_input = input(f"Enter new description (current: '{current_task.description}', press Enter to keep current): ").strip()
        new_description = new_description_input if new_description_input else None

        try:
            updated_task = self.task_manager.update_task(task_id, new_title, new_description)
            print(f"Task ID {updated_task.id} updated successfully.")
        except Exception as e:
            print(f"Error updating task: {e}")

    def handle_mark_complete(self):
        """
        Handles the Mark Complete functionality.
        """
        try:
            task_id_input = input("Enter task ID to mark complete/incomplete: ").strip()
            task_id = int(task_id_input)
        except ValueError:
            print("Error: Task ID must be a valid integer.")
            return

        try:
            updated_task = self.task_manager.toggle_complete(task_id)
            status = "completed" if updated_task.completed else "pending"
            print(f"Task ID {updated_task.id} marked as {status}.")
        except Exception as e:
            print(f"Error toggling task completion: {e}")

    def handle_delete_task(self):
        """
        Handles the Delete Task functionality.
        """
        try:
            task_id_input = input("Enter task ID to delete: ").strip()
            task_id = int(task_id_input)
        except ValueError:
            print("Error: Task ID must be a valid integer.")
            return

        try:
            deleted_task = self.task_manager.delete_task(task_id)
            print(f"Task ID {deleted_task.id} ('{deleted_task.title}') deleted successfully.")
        except Exception as e:
            print(f"Error deleting task: {e}")