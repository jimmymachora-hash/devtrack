
# DevTrack - Python Project Management CLI Tool

DevTrack is a command-line project management application built with Python. It allows users to manage projects, organize tasks, assign contributors, and track task completion through a simple and interactive command-line interface.

## Features

- Create and list users.
- Create projects and assign them to users.
- View projects belonging to a specific user.
- Update project titles and descriptions.
- Create and update project tasks.
- Assign multiple contributors to tasks.
- Mark tasks as completed.
- Display tasks and their completion status.
- Automatically save and load data using JSON.
- Interactive command-line interface powered by argparse.
- Formatted terminal output using Rich.

## Technologies Used

- Python 3.10+
- argparse
- JSON
- Rich
- pytest

## Project Structure

```text
devtrack/
├── data/
│   └── database.json
├── lib/
│   ├── __init__.py
│   ├── cli.py
│   ├── manager.py
│   ├── models.py
│   ├── project.py
│   ├── task.py
│   └── user.py
├── tests/
│   ├── __init__.py
│   └── test_manager.py
├── main.py
├── requirements.txt
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd devtrack
```

### 2. Create a virtual environment

```bash
python3 -m venv venv
```

### 3. Activate the virtual environment

On Linux or macOS:

```bash
source venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

## Usage

Run the application using:

```bash
python3 main.py --help
```

### Add a user

```bash
python3 main.py add-user --name "Alex" --email "alex@gmail.com"
```

### List users

```bash
python3 main.py list-users
```

### Create a project

```bash
python3 main.py add-project --user 1 --title "Website Development" --description "Build a company website"
```

### List a user's projects

```bash
python3 main.py list-projects --user 1
```

### Update a project

```bash
python3 main.py update-project --project 1 --title "Updated Website Project"
```

### Create a task

```bash
python3 main.py add-task --project 1 --title "Design Homepage" --description "Create the website homepage"
```

### Update a task

```bash
python3 main.py update-task --task 1 --title "Build Homepage"
```

### Assign a contributor

```bash
python3 main.py assign-contributor --task 1 --user 2
```

### Complete a task

```bash
python3 main.py complete-task --task 1
```

### List project tasks

```bash
python3 main.py list-tasks --project 1
```

## Data Persistence

DevTrack uses a JSON database located at `data/database.json`.

Users, projects, tasks, contributors, and task completion statuses are saved automatically. Existing records are loaded when the application starts.

## Running Tests

Run the automated test suite using:

```bash
pytest -v
```

The project includes tests for user creation, project creation, task creation, task completion, data persistence, error handling, and updating projects and tasks.

## Author

**Jonathan Jimmy Machora**

## License

This project was developed for educational purposes as part of a Python software engineering project.
