from dataclasses import dataclass


@dataclass
class Task:
    """
    Represents a task in the todo application.
    
    Attributes:
        id: Unique identifier for the task (auto-incrementing)
        title: Title of the task (required)
        description: Description of the task (optional, default is empty string)
        completed: Status of the task (required, default is False)
    """
    id: int
    title: str
    description: str = ""
    completed: bool = False