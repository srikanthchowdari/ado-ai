# ado-ai

## Overview

A Python-based application development toolkit featuring a command-line to-do list manager. This project demonstrates best practices for building CLI applications using Python's `argparse` module and JSON-based persistent storage.

## Features

### To-Do CLI Application
- **Add tasks**: Create new tasks with optional descriptions
- **List tasks**: View all tasks or filter to show only pending tasks
- **Mark complete**: Mark tasks as completed
- **Delete tasks**: Remove tasks from the list
- **Persistent storage**: All tasks are saved in JSON format

## Project Structure

```
ado-ai/
├── src/
│   └── todo.py           # Main CLI application
├── tasks.json            # Task storage file (generated)
├── requirements.txt      # Project dependencies
├── .gitignore            # Git ignore rules for Python projects
└── README.md             # This file
```

## Installation

1. Clone the repository:
```bash
git clone https://github.com/srikanthchowdari/ado-ai.git
cd ado-ai
```

2. Install dependencies (optional, for development):
```bash
pip install -r requirements.txt
```

## Usage

### Add a task
```bash
python src/todo.py add "Buy groceries"
python src/todo.py add "Complete project" --description "Finish by Friday"
```

### List tasks
```bash
# Show all tasks
python src/todo.py list

# Show only pending tasks
python src/todo.py list --pending
```

### Mark a task as completed
```bash
python src/todo.py complete 1
```

### Delete a task
```bash
python src/todo.py delete 1
```

## Task Storage Format

Tasks are stored in `tasks.json` with the following structure:

```json
[
  {
    "id": 1,
    "title": "Buy groceries",
    "description": "",
    "completed": false,
    "created_at": "2024-02-09T10:30:00.123456"
  }
]
```

## Requirements

- Python 3.7+
- No external dependencies required for core functionality
- Optional: Development tools (pytest, black, flake8, mypy) for testing and code quality

## License

MIT License
