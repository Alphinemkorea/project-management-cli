# Project Management CLI Tool

## Overview

A command-line application built with Python that allows administrators to manage users, projects, and tasks.

The application demonstrates:

- Object-Oriented Programming (OOP)
- Inheritance
- Encapsulation
- File Persistence using JSON
- Command-Line Interfaces with argparse
- Unit Testing with pytest
- External Package Usage (Rich)

---

## Features

### User Management

- Add users
- List users
- Delete users

### Project Management

- Add projects
- List projects
- Search projects by user
- Update project titles

### Task Management

- Add tasks to projects
- Mark tasks as completed

### Data Persistence

- Save all data to JSON
- Load saved data automatically

---

## Installation

Clone the repository:

```bash
git clone <repository-url>
cd project-management-cli
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Running the Application

### Add User

```bash
python3 main.py add-user --name "Alex" --email "alex@gmail.com"
```

### List Users

```bash
python3 main.py list-users
```

### Add Project

```bash
python3 main.py add-project \
--user "Alex" \
--title "CLI Tool" \
--description "Final Python Project" \
--due-date "2026-07-01"
```

### List Projects

```bash
python3 main.py list-projects
```

### Search Projects

```bash
python3 main.py search-projects --user "Alex"
```

### Update Project

```bash
python3 main.py update-project \
--old-title "CLI Tool" \
--new-title "Advanced CLI Tool"
```

### Add Task

```bash
python3 main.py add-task \
--project "Advanced CLI Tool" \
--title "Implement Task Feature" \
--assigned-to "Alex"
```

### Complete Task

```bash
python3 main.py complete-task --task-id 1
```

### Delete User

```bash
python3 main.py delete-user --email "alex@gmail.com"
```

---

## Testing

Run tests using:

```bash
pytest
```

or

```bash
python3 -m pytest
```

---

## Technologies Used

- Python 3
- argparse
- json
- pytest
- rich

---

## Future Improvements

- User authentication
- Project deletion
- Task deletion
- Task assignment updates
- Due-date reminders
- Database integration using SQLite

---

## Author

Alphine Mkorea