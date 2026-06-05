# ☀️ SunList

A modern task management web application built with Django that helps users organize daily activities, manage personal tasks, and track progress efficiently.

## Features

- User registration and authentication
- Personal task dashboard
- Create, edit and delete tasks
- Task priorities (Low, Medium, High)
- Task filtering and search
- Overdue task detection
- Dashboard statistics
- Responsive design

---

# Login Page

<img src="./screenshots/login.png" alt="Login Page" width="100%">

---

# Registration Page

<img src="./screenshots/register.png" alt="Registration Page" width="100%">

---

# Task Dashboard

<img src="./screenshots/tasks.png" alt="Task Dashboard" width="100%">

---

# Create New Task

<img src="./screenshots/create-task.png" alt="Create Task" width="100%">

---

## Technology Stack

- Python 3.12
- Django
- HTML5
- CSS3
- JavaScript
- SQLite

---

## Installation

### macOS / Linux

```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/python manage.py migrate
.venv/bin/python manage.py runserver
```

### Windows

```powershell
python -m venv .venv
.\.venv\Scripts\python -m pip install -r requirements.txt
.\.venv\Scripts\python manage.py migrate
.\.venv\Scripts\python manage.py runserver
```

Open:

```text
http://127.0.0.1:8000/
```