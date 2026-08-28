# Personal Task Manager

A Python-based **Personal Task Manager** developed as part of the **4COSC001W – Software Development I** coursework at the Informatics Institute of Technology (IIT), affiliated with the University of Westminster.

The project was developed progressively, moving from basic list-based task management to structured JSON persistence and finally to a graphical user interface using **Tkinter, Classes, and Objects**.

## Project Overview

The Personal Task Manager allows users to manage tasks containing:

* Task name
* Description
* Priority
* Due date

The application demonstrates the progression of Python programming concepts through multiple development stages.

### Development Stages

| Stage   | Main Concepts       | Description                                               |
| ------- | ------------------- | --------------------------------------------------------- |
| Stage 1 | Lists & CRUD        | Basic Create, Read, Update, and Delete operations         |
| Stage 2 | Text Files          | Saving and loading tasks using text file handling         |
| Stage 3 | Dictionaries & JSON | Structured task storage and JSON persistence              |
| Stage 4 | OOP & Tkinter       | GUI-based task viewing, filtering, searching, and sorting |

This repository focuses on the **Stage 3 and Stage 4 implementations**.

---

# Features

## Stage 3 – Dictionaries & JSON

* Store tasks using Python dictionaries
* Maintain multiple tasks using a list of dictionaries
* Add, view, update, and delete tasks
* Save tasks to a JSON file
* Load tasks from a JSON file
* Handle invalid or malformed JSON data
* Handle file-related errors
* Validate user input
* Provide feedback for successful and unsuccessful operations

### Example Task Structure

```json
{
    "name": "Complete project",
    "description": "Finish the software development coursework",
    "priority": "High",
    "due_date": "2025-04-21"
}
```

---

# Stage 4 – Tkinter GUI

Stage 4 extends the task manager by introducing a graphical user interface using Python's **Tkinter** library.

### GUI Features

* User-friendly graphical interface
* Task display using `ttk.Treeview`
* Task Name search/filter
* Priority filtering
* Due Date filtering
* Interactive filtering
* Sorting by task attributes
* Clickable table column headers
* JSON-based persistent storage
* Object-oriented design

---

# Object-Oriented Design

Stage 4 uses three main classes.

## `Task`

Represents an individual task.

### Properties

* `name`
* `description`
* `priority`
* `due_date`

### Main Method

* `to_dict()` – converts a Task object into a dictionary for JSON storage.

---

## `TaskManager`

Responsible for managing task data and JSON persistence.

### Main Responsibilities

* Load tasks from JSON
* Store task objects
* Filter tasks
* Sort tasks

### Main Methods

```text
__init__()
load_tasks_from_json()
get_filtered_tasks()
sort_tasks()
```

---

## `TaskManagerGUI`

Responsible for creating and managing the Tkinter interface.

### Main Responsibilities

* Create the application window
* Display tasks
* Apply filters
* Sort tasks
* Update the Treeview

### Main Methods

```text
__init__()
setup_gui()
populate_tree()
apply_filter()
sort_tasks()
```

---

# Technologies Used

* **Python**
* **JSON**
* **Tkinter**
* **Object-Oriented Programming (OOP)**
* **Lists**
* **Dictionaries**
* **File Handling**
* **ttk.Treeview**

No external Python libraries are required for the core application.

---

# How to Run

## Requirements

Install **Python 3.x** on your computer.

You can check your Python version using:

```bash
python --version
```

## Run Stage 3

Navigate to the Stage 3 directory:

```bash
cd stage3
```

Run the Python program:

```bash
python task_manager.py
```

The program will load and save task information using the JSON file.

---

## Run Stage 4

Navigate to the Stage 4 directory:

```bash
cd stage4
```

Run the GUI application:

```bash
python task_gui.py
```

The Tkinter window should open and display the tasks stored in the JSON file.

---

# Filtering Tasks

The Stage 4 GUI allows tasks to be filtered using:

### Task Name

Enter a complete or partial task name.

Example:

```text
project
```

The application displays tasks whose names contain the entered keyword.

### Priority

Select a priority from the dropdown:

```text
High
Medium
Low
```

### Due Date

Enter a date using the format:

```text
YYYY-MM-DD
```

Example:

```text
2025-04-21
```

Multiple filters can be applied at the same time.

---

# Sorting Tasks

Tasks can be sorted using the Treeview column headers.

Available sorting fields include:

* Name
* Description
* Priority
* Due Date

For example, clicking the **Due Date** column allows tasks to be ordered according to their due dates.

---

# JSON Persistence

Task information is stored in a JSON file so that data can be preserved between program executions.

Example:

```json
[
    {
        "name": "Complete coursework",
        "description": "Finish the Personal Task Manager",
        "priority": "High",
        "due_date": "2025-04-21"
    },
    {
        "name": "Buy groceries",
        "description": "Milk, bread and eggs",
        "priority": "Medium",
        "due_date": "2025-04-22"
    }
]
```

This makes the task data structured, readable, and easy to process using Python.

---

# Testing

The project includes testing for important JSON operations.

### Stage 3 Testing

Testing includes:

* Saving valid task data
* Saving an empty task list
* Loading a valid JSON file
* Loading a malformed JSON file
* Handling errors without crashing

### Example Test Cases

| Test Case            | Expected Result                   | Result |
| -------------------- | --------------------------------- | ------ |
| Save valid task      | Task is correctly saved to JSON   | Pass   |
| Save empty task list | Empty JSON list `[]` is created   | Pass   |
| Load valid JSON      | Tasks are loaded correctly        | Pass   |
| Load malformed JSON  | Error is handled without crashing | Pass   |

---

# Application

The Stage 4 GUI provides a visual interface for viewing and managing task information.

Main interface components include:

* Application title
* Task Name search field
* Priority dropdown
* Due Date field
* Filter button
* Task display table
* Sortable column headers

Screenshots and detailed documentation are available in the project documentation.

---

# Learning Outcomes

This project demonstrates the following programming and software development concepts:

* Problem analysis and algorithm design
* Python programming
* Lists and dictionaries
* CRUD operations
* File input/output
* JSON serialization and deserialization
* Exception handling
* Input validation
* Object-oriented programming
* Classes and objects
* GUI development with Tkinter
* Data filtering and sorting
* Use of an Integrated Development Environment (IDE)

---

# Academic Project

**Module:** 4COSC001W – Software Development I
**Institution:** Informatics Institute of Technology (IIT), Sri Lanka
**Affiliation:** University of Westminster
**Assignment Type:** Individual Coursework
**Programming Language:** Python

This project was developed as an academic coursework submission.

---

# Author

**Yahani Chalakshana Dissanayake**

BSc (Hons) Computer Science
Informatics Institute of Technology (IIT), Sri Lanka
University of Westminster
