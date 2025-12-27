# CLI Interface Contract: Basic In-Memory Todo Console App (Phase I)

## Overview
This document describes the command-line interface contract for the todo console application.

## Menu Options
The application presents a numbered menu with the following options:
1. Add Task
2. List Tasks
3. Update Task
4. Mark Complete
5. Delete Task
6. Exit

## Command Interface
Each operation is accessed through the interactive menu system.

### Add Task
- **Input**: Title (required), Description (optional)
- **Validation**: Title must not be empty
- **Output**: Confirmation message with assigned ID
- **Error Handling**: Shows error if title is empty

### List Tasks
- **Input**: None
- **Output**: Numbered list of all tasks with ID, title, description, and status indicator ([ ] pending, [✓] completed)
- **Error Handling**: Shows message if no tasks exist

### Update Task
- **Input**: Task ID, new title (optional), new description (optional)
- **Validation**: Task ID must be valid integer, title must not be empty if provided
- **Output**: Confirmation message
- **Error Handling**: Shows error for invalid ID or empty title

### Mark Complete
- **Input**: Task ID
- **Validation**: Task ID must be valid integer
- **Output**: Confirmation message
- **Error Handling**: Shows error for invalid ID

### Delete Task
- **Input**: Task ID
- **Validation**: Task ID must be valid integer
- **Output**: Confirmation message
- **Error Handling**: Shows error for invalid ID

### Exit
- **Input**: None
- **Output**: Clean exit from application