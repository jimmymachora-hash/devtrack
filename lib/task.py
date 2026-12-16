
class Task:
    def __init__(self, task_id, title, description, project_id):
        self.task_id = task_id
        self.title = title
        self.description = description
        self.project_id = project_id
        self.completed = False
        self.contributors = []

    def add_contributor(self, user_id):
        if user_id not in self.contributors:
            self.contributors.append(user_id)

    def mark_completed(self):
        self.completed = True

    def display_info(self):
        return {
            "task_id": self.task_id,
            "title": self.title,
            "description": self.description,
            "project_id": self.project_id,
            "completed": self.completed,
            "contributors": self.contributors
        }

    def __str__(self):
        status = "Completed" if self.completed else "Pending"
        return f"Task: {self.title} [{status}]"
