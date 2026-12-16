
import json
import os

from lib.user import User
from lib.project import Project
from lib.task import Task


class ProjectManager:
    def __init__(self, data_file="data/database.json"):
        self.data_file = data_file
        self.users = {}
        self.projects = {}
        self.tasks = {}
        self.load_data()

    def add_user(self, name, email):
        user_id = str(len(self.users) + 1)
        user = User(user_id, name, email)
        self.users[user_id] = user
        self.save_data()
        return user

    def add_project(self, user_id, title, description):
        if user_id not in self.users:
            raise ValueError("User not found.")

        project_id = str(len(self.projects) + 1)
        project = Project(project_id, title, description, user_id)
        self.projects[project_id] = project
        self.users[user_id].add_project(project)
        self.save_data()
        return project

    def add_task(self, project_id, title, description):
        if project_id not in self.projects:
            raise ValueError("Project not found.")

        task_id = str(len(self.tasks) + 1)
        task = Task(task_id, title, description, project_id)
        self.tasks[task_id] = task
        self.projects[project_id].add_task(task)
        self.save_data()
        return task

    def update_project(self, project_id, title=None, description=None):
        if project_id not in self.projects:
            raise ValueError("Project not found.")

        project = self.projects[project_id]

        if title:
            project.title = title
        if description:
            project.description = description

        self.save_data()
        return project

    def update_task(self, task_id, title=None, description=None):
        if task_id not in self.tasks:
            raise ValueError("Task not found.")

        task = self.tasks[task_id]

        if title:
            task.title = title
        if description:
            task.description = description

        self.save_data()
        return task

    def assign_contributor(self, task_id, user_id):
        if task_id not in self.tasks:
            raise ValueError("Task not found.")
        if user_id not in self.users:
            raise ValueError("User not found.")

        self.tasks[task_id].add_contributor(user_id)
        self.save_data()

    def complete_task(self, task_id):
        if task_id not in self.tasks:
            raise ValueError("Task not found.")

        self.tasks[task_id].mark_completed()
        self.save_data()

    def get_user_projects(self, user_id):
        if user_id not in self.users:
            raise ValueError("User not found.")

        return [
            project for project in self.projects.values()
            if project.user_id == user_id
        ]

    def save_data(self):
        directory = os.path.dirname(self.data_file)
        os.makedirs(directory or ".", exist_ok=True)

        data = {
            "users": {
                uid: {
                    "name": user.name,
                    "email": user.email
                }
                for uid, user in self.users.items()
            },
            "projects": {
                pid: project.display_info()
                for pid, project in self.projects.items()
            },
            "tasks": {
                tid: task.display_info()
                for tid, task in self.tasks.items()
            }
        }

        with open(self.data_file, "w", encoding="utf-8") as file:
            json.dump(data, file, indent=4)

    def load_data(self):
        if not os.path.exists(self.data_file):
            return

        try:
            with open(self.data_file, "r", encoding="utf-8") as file:
                data = json.load(file)

            for uid, details in data.get("users", {}).items():
                self.users[uid] = User(
                    uid,
                    details["name"],
                    details["email"]
                )

            for pid, details in data.get("projects", {}).items():
                project = Project(
                    pid,
                    details["title"],
                    details["description"],
                    details["user_id"]
                )
                self.projects[pid] = project

                if project.user_id in self.users:
                    self.users[project.user_id].add_project(project)

            for tid, details in data.get("tasks", {}).items():
                task = Task(
                    tid,
                    details["title"],
                    details["description"],
                    details["project_id"]
                )
                task.completed = details["completed"]
                task.contributors = details["contributors"]
                self.tasks[tid] = task

                if task.project_id in self.projects:
                    self.projects[task.project_id].add_task(task)

        except (json.JSONDecodeError, KeyError, TypeError) as error:
            raise ValueError(
                f"Could not load database: {error}"
            ) from error
