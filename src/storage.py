from typing import List
from .task import Task


class InMemoryTaskManager:
    """
    Manages tasks in memory using a list.
    """

    def __init__(self):
        """
        Initializes the task manager with an empty list of tasks.
        """
        self._tasks: List[Task] = []
        self._next_id: int = 1

    def get_next_id(self) -> int:
        """
        Returns the next available ID and increments the counter.

        Returns:
            The next available ID for a task.
        """
        current_id = self._next_id
        self._next_id += 1
        return current_id

    def add_task(self, title: str, description: str = "") -> Task:
        """
        Adds a new task with the given title and description.

        Args:
            title: The title of the task (required).
            description: The description of the task (optional).

        Returns:
            The newly created Task instance.
        """
        task_id = self.get_next_id()
        task = Task(id=task_id, title=title, description=description, completed=False)
        self._tasks.append(task)
        return task

    def list_tasks(self) -> List[Task]:
        """
        Returns a list of all tasks.

        Returns:
            A list containing all Task instances.
        """
        return self._tasks.copy()  # Return a copy to prevent external modification

    def get_task_by_id(self, task_id: int) -> Task:
        """
        Retrieves a task by its ID.

        Args:
            task_id: The ID of the task to retrieve.

        Returns:
            The Task instance with the specified ID.

        Raises:
            ValueError: If no task with the given ID exists.
        """
        for task in self._tasks:
            if task.id == task_id:
                return task
        raise ValueError(f"Task with ID {task_id} not found")

    def update_task(self, task_id: int, title: str = None, description: str = None) -> Task:
        """
        Updates a task's title and/or description by its ID.

        Args:
            task_id: The ID of the task to update.
            title: The new title for the task (optional).
            description: The new description for the task (optional).

        Returns:
            The updated Task instance.

        Raises:
            ValueError: If no task with the given ID exists.
        """
        task = self.get_task_by_id(task_id)

        if title is not None:
            task.title = title
        if description is not None:
            task.description = description

        return task

    def toggle_complete(self, task_id: int) -> Task:
        """
        Toggles the completion status of a task by its ID.

        Args:
            task_id: The ID of the task to toggle.

        Returns:
            The updated Task instance with toggled completion status.

        Raises:
            ValueError: If no task with the given ID exists.
        """
        task = self.get_task_by_id(task_id)
        task.completed = not task.completed
        return task

    def delete_task(self, task_id: int) -> Task:
        """
        Removes a task by its ID.

        Args:
            task_id: The ID of the task to delete.

        Returns:
            The deleted Task instance.

        Raises:
            ValueError: If no task with the given ID exists.
        """
        task = self.get_task_by_id(task_id)
        self._tasks.remove(task)
        return task