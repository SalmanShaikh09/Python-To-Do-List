# Python To-Do List Application

## Project Overview

The Python To-Do List Application is a command-line task management system developed using Python. It helps users organize and manage their everyday tasks in one place.

The application allows users to create new tasks, view existing tasks, search and filter tasks, update task information, delete tasks, and track task completion status.

It also uses JSON file handling to store task information permanently. This means users can close the application and reopen it later without losing their previously saved tasks.

This project was developed to practice Python programming concepts and understand how to build a practical, menu-driven application.

## Features

### 1. Add New Task
- Create a new task with a unique ID.
- Enter task title, category, priority, and due date.
- Automatically set the initial completion status to `False`.
- Validate user input and prevent duplicate task IDs.

### 2. View All Tasks
- Display all available tasks.
- Show task information, including ID, title, category, priority, due date, and completion status.

### 3. Search Tasks
Search for tasks using:
- Task ID
- Title
- Category
- Priority
- Due date

### 4. Filter Tasks
Filter tasks based on:
- Category
- Priority
- Completion status
- Due date

### 5. Update Tasks
Update existing task information:
- Task ID
- Title
- Category
- Priority
- Completion status
- Due date

### 6. Delete Tasks
- Delete a task using its unique ID.
- Display an appropriate message if the task is not found.

### 7. Mark Task as Completed
- Change a task's completion status.
- Mark tasks as either completed (`True`) or pending (`False`).

### 8. View Pending Tasks
Display all tasks that are not yet completed.

### 9. View Completed Tasks
Display all tasks that have been completed.

## How the Application Works

The application uses a menu-driven approach. When the program starts, users are presented with different options.

Users select an option by entering its corresponding number. Based on the selection, the application performs the requested operation.

Tasks are stored in a Python list containing dictionaries. Each dictionary represents an individual task.

A task contains the following information:

| Field | Description |
|---|---|
| ID | Unique task identifier |
| Title | Name or description of the task |
| Category | Task category |
| Priority | High, Medium, or Low |
| Due Date | Deadline of the task |
| Completed | Completion status (True/False) |

## JSON Data Storage

This project uses Python's built-in `json` module for data persistence.

Two important functions are used:

- `save_tasks()` – Saves the current task list into a JSON file using `json.dump()`.
- `load_tasks()` – Loads previously saved tasks from the JSON file using `json.load()`.

Whenever a task is added, updated, deleted, or marked as completed, the updated information is saved to `tasks.json`.

This allows the application to retain task information even after it is closed.

The `tasks.json` file is generated automatically when the first task is added.

## Technologies Used

- Python 3
- JSON
- Datetime module
- Visual Studio Code

## Python Concepts Practiced

- Variables and Data Types
- Lists and Dictionaries
- Conditional Statements
- For and While Loops
- Functions
- Exception Handling (`try-except`)
- File Handling
- JSON Serialization and Deserialization
- String Methods
- Date and Time Validation
- CRUD Operations (Create, Read, Update, Delete)

## How to Run the Project

1. Install Python 3 on your computer.
2. Clone or download this repository.
3. Open the project folder in Visual Studio Code.
4. Open the terminal.
5. Run the following command:

```bash
python main.py
```

## Project Structure

```text
Python-To-Do-List/
│
├── main.py
├── README.md
├── .gitignore
└── tasks.json (generated locally)
```

Note: `tasks.json` is excluded from the public repository to avoid sharing personal task data. The application creates it automatically when needed.

## Future Improvements

- Add a graphical user interface (GUI).
- Implement task sorting by priority and due date.
- Add task reminders.
- Improve the overall user experience.

## Author

Developed as a Python intermediate-level learning project.





## Screenshots

### 1. View All Tasks
![View All Tasks](screenshots/view-all-tasks.png)

### 2. Add New Task
![Add New Task](screenshots/add-task.png)

### 3. Search Task
![Search Task](screenshots/search-task.png)

