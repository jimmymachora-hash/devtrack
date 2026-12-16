
from lib.manager import ProjectManager


def test_add_user(tmp_path):
    database = tmp_path / "database.json"
    manager = ProjectManager(str(database))

    user = manager.add_user("Alex", "alex@gmail.com")

    assert user.name == "Alex"
    assert user.email == "alex@gmail.com"
    assert database.exists()


def test_add_project(tmp_path):
    database = tmp_path / "database.json"
    manager = ProjectManager(str(database))

    user = manager.add_user("Alex", "alex@gmail.com")
    project = manager.add_project(
        user.user_id,
        "DevTrack",
        "Project management application"
    )

    assert project.title == "DevTrack"
    assert project.user_id == user.user_id
    assert project in user.projects


def test_add_task(tmp_path):
    database = tmp_path / "database.json"
    manager = ProjectManager(str(database))

    user = manager.add_user("Alex", "alex@gmail.com")
    project = manager.add_project(
        user.user_id,
        "DevTrack",
        "Project management application"
    )

    task = manager.add_task(
        project.project_id,
        "Build CLI",
        "Create command line interface"
    )

    assert task.title == "Build CLI"
    assert task in project.tasks
    assert task.completed is False


def test_complete_task(tmp_path):
    database = tmp_path / "database.json"
    manager = ProjectManager(str(database))

    user = manager.add_user("Alex", "alex@gmail.com")
    project = manager.add_project(
        user.user_id,
        "DevTrack",
        "Project management application"
    )

    task = manager.add_task(
        project.project_id,
        "Build CLI",
        "Create command line interface"
    )

    manager.complete_task(task.task_id)

    assert task.completed is True


def test_data_persistence(tmp_path):
    database = tmp_path / "database.json"
    manager = ProjectManager(str(database))

    user = manager.add_user("Alex", "alex@gmail.com")
    manager.add_project(
        user.user_id,
        "DevTrack",
        "Project management application"
    )

    new_manager = ProjectManager(str(database))

    assert len(new_manager.users) == 1
    assert len(new_manager.projects) == 1
    assert new_manager.users["1"].name == "Alex"


def test_invalid_user(tmp_path):
    database = tmp_path / "database.json"
    manager = ProjectManager(str(database))

    try:
        manager.add_project(
            "999",
            "Unknown Project",
            "Testing invalid user"
        )
        assert False, "Expected ValueError"
    except ValueError:
        assert True
def test_update_project(tmp_path):
    database = tmp_path / "database.json"
    manager = ProjectManager(str(database))

    user = manager.add_user("Alex", "alex@gmail.com")
    project = manager.add_project(
        user.user_id,
        "Old Project",
        "Old description"
    )

    manager.update_project(
        project.project_id,
        title="New Project",
        description="New description"
    )

    assert project.title == "New Project"
    assert project.description == "New description"


def test_update_task(tmp_path):
    database = tmp_path / "database.json"
    manager = ProjectManager(str(database))

    user = manager.add_user("Alex", "alex@gmail.com")
    project = manager.add_project(
        user.user_id,
        "DevTrack",
        "Project management application"
    )

    task = manager.add_task(
        project.project_id,
        "Old Task",
        "Old description"
    )

    manager.update_task(
        task.task_id,
        title="New Task",
        description="New description"
    )

    assert task.title == "New Task"
    assert task.description == "New description"