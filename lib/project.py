
class Project:
    def __init__(self, project_id, title, description, user_id):
        self.project_id = project_id
        self.title = title
        self.description = description
        self.user_id = user_id
        self.tasks = []

    def add_task(self, task):
        self.tasks.append(task)

    def display_info(self):
        return {
            "project_id": self.project_id,
            "title": self.title,
            "description": self.description,
            "user_id": self.user_id,
            "tasks": [task.task_id for task in self.tasks]
        }

    def __str__(self):
        return f"Project: {self.title} (Owner ID: {self.user_id})"
