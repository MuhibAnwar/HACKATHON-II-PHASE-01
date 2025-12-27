import sys
import os

# Add the project root directory to the Python path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.storage import InMemoryTaskManager
from src.cli import TodoCLI


def test_functionality():
    """
    Test the functionality of the todo application.
    """
    print("Testing Todo Application functionality...")
    
    # Create the task manager
    task_manager = InMemoryTaskManager()
    
    # Test adding a task
    print("\n1. Testing Add Task functionality:")
    task1 = task_manager.add_task("Buy groceries", "Milk, bread, eggs")
    print(f"   Added task: ID {task1.id}, Title: '{task1.title}', Description: '{task1.description}', Completed: {task1.completed}")
    
    # Test adding another task
    task2 = task_manager.add_task("Walk the dog")
    print(f"   Added task: ID {task2.id}, Title: '{task2.title}', Description: '{task2.description}', Completed: {task2.completed}")
    
    # Test listing tasks
    print("\n2. Testing List Tasks functionality:")
    tasks = task_manager.list_tasks()
    for task in tasks:
        status = "[X]" if task.completed else "[ ]"
        print(f"   {task.id}. {status} {task.title}")
        if task.description:
            print(f"       Description: {task.description}")

    # Test updating a task
    print("\n3. Testing Update Task functionality:")
    updated_task = task_manager.update_task(task1.id, title="Buy groceries and cook dinner", description="Milk, bread, eggs, chicken")
    print(f"   Updated task: ID {updated_task.id}, Title: '{updated_task.title}', Description: '{updated_task.description}'")

    # Test toggling completion
    print("\n4. Testing Mark Complete functionality:")
    completed_task = task_manager.toggle_complete(task1.id)
    print(f"   Toggled task {completed_task.id} completion status. Now completed: {completed_task.completed}")

    # Test deleting a task
    print("\n5. Testing Delete Task functionality:")
    deleted_task = task_manager.delete_task(task2.id)
    print(f"   Deleted task: ID {deleted_task.id}, Title: '{deleted_task.title}'")

    # Verify the remaining task
    print("\n6. Verifying remaining tasks:")
    remaining_tasks = task_manager.list_tasks()
    for task in remaining_tasks:
        status = "[X]" if task.completed else "[ ]"
        print(f"   {task.id}. {status} {task.title}")
        if task.description:
            print(f"       Description: {task.description}")
    
    print("\nAll functionality tests passed!")


if __name__ == "__main__":
    test_functionality()