
import argparse

from rich.console import Console
from rich.table import Table

from lib.manager import ProjectManager

console = Console()


def create_parser():
    parser = argparse.ArgumentParser(
        description="DevTrack - Project Management CLI Tool"
    )

    subparsers = parser.add_subparsers(
        dest="command",
        required=True
    )

    # Add user
    user_parser = subparsers.add_parser("add-user")
    user_parser.add_argument("--name", required=True)
    user_parser.add_argument("--email", required=True)

    # List users
    subparsers.add_parser("list-users")

    # Add project
    project_parser = subparsers.add_parser("add-project")
    project_parser.add_argument("--user", required=True)
    project_parser.add_argument("--title", required=True)
    project_parser.add_argument("--description", default="No description")

    # List projects
    project_list = subparsers.add_parser("list-projects")
    project_list.add_argument("--user", required=True)

    # Update project
    update_parser = subparsers.add_parser("update-project")
    update_parser.add_argument("--project", required=True)
    update_parser.add_argument("--title")
    update_parser.add_argument("--description")

    # Add task
    task_parser = subparsers.add_parser("add-task")
    task_parser.add_argument("--project", required=True)
    task_parser.add_argument("--title", required=True)
    task_parser.add_argument("--description", default="No description")

    # Update task
    update_task_parser = subparsers.add_parser("update-task")
    update_task_parser.add_argument("--task", required=True)
    update_task_parser.add_argument("--title")
    update_task_parser.add_argument("--description")

    # Complete task
    complete_parser = subparsers.add_parser("complete-task")
    complete_parser.add_argument("--task", required=True)

    # Assign contributor
    contributor_parser = subparsers.add_parser("assign-contributor")
    contributor_parser.add_argument("--task", required=True)
    contributor_parser.add_argument("--user", required=True)

    # List tasks
    task_list = subparsers.add_parser("list-tasks")
    task_list.add_argument("--project", required=True)

    return parser


def run_cli():
    parser = create_parser()
    args = parser.parse_args()

    manager = ProjectManager()

    try:
        if args.command == "add-user":
            user = manager.add_user(args.name, args.email)
            console.print(f"[green]User created: {user}[/green]")

        elif args.command == "list-users":
            table = Table(title="DevTrack Users")
            table.add_column("ID")
            table.add_column("Name")
            table.add_column("Email")

            for user_id, user in manager.users.items():
                table.add_row(user_id, user.name, user.email)

            console.print(table)

        elif args.command == "add-project":
            project = manager.add_project(
                args.user,
                args.title,
                args.description
            )
            console.print(f"[green]Project created: {project}[/green]")

        elif args.command == "list-projects":
            projects = manager.get_user_projects(args.user)

            table = Table(title="User Projects")
            table.add_column("ID")
            table.add_column("Title")
            table.add_column("Description")

            for project in projects:
                table.add_row(
                    project.project_id,
                    project.title,
                    project.description
                )

            console.print(table)

        elif args.command == "update-project":
            if not args.title and not args.description:
                raise ValueError(
                    "Provide at least --title or --description."
                )

            project = manager.update_project(
                args.project,
                args.title,
                args.description
            )

            console.print(
                f"[green]Project updated: {project}[/green]"
            )

        elif args.command == "add-task":
            task = manager.add_task(
                args.project,
                args.title,
                args.description
            )
            console.print(f"[green]Task created: {task}[/green]")

        elif args.command == "update-task":
            if not args.title and not args.description:
                raise ValueError(
                    "Provide at least --title or --description."
                )

            task = manager.update_task(
                args.task,
                args.title,
                args.description
            )

            console.print(
                f"[green]Task updated: {task}[/green]"
            )

        elif args.command == "complete-task":
            manager.complete_task(args.task)
            console.print("[green]Task completed successfully![/green]")

        elif args.command == "assign-contributor":
            manager.assign_contributor(args.task, args.user)
            console.print("[green]Contributor assigned successfully![/green]")

        elif args.command == "list-tasks":
            if args.project not in manager.projects:
                raise ValueError("Project not found.")

            project = manager.projects[args.project]

            table = Table(title=f"Tasks for {project.title}")
            table.add_column("ID")
            table.add_column("Title")
            table.add_column("Status")
            table.add_column("Contributors")

            for task in project.tasks:
                status = "Completed" if task.completed else "Pending"

                table.add_row(
                    task.task_id,
                    task.title,
                    status,
                    ", ".join(task.contributors)
                )

            console.print(table)

    except ValueError as error:
        console.print(f"[red]Error: {error}[/red]")
    except OSError as error:
        console.print(f"[red]File error: {error}[/red]")


if __name__ == "__main__":
    run_cli()
