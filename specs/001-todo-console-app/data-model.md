# Data Model: Basic In-Memory Todo Console App (Phase I)

## Task Entity

### Fields
- **id**: int (auto-incrementing, required)
  - Unique identifier for each task
  - Starts from 1 and increments with each new task
- **title**: str (required)
  - The task title that describes what needs to be done
  - Must not be empty when creating or updating
- **description**: str (optional, default: "")
  - Additional details about the task
  - Can be empty or null
- **completed**: bool (required, default: False)
  - Indicates whether the task has been completed
  - False for pending tasks, True for completed tasks

### Validation Rules
- Title must not be empty or contain only whitespace
- ID must be a positive integer
- Completed field must be a boolean value

### State Transitions
- **Pending to Completed**: When user marks task as complete
- **Completed to Pending**: When user marks task as incomplete (toggles completion status)