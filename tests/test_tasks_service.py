from app import create_app
from app.extensions import db
from app.models.task import Task
from app.services.task_service import TaskService


def test_task_crud_flow():
    app = create_app(
        {
            "SQLALCHEMY_DATABASE_URI": "sqlite:///:memory:",
            "TESTING": True,
        }
    )

    with app.app_context():
        db.drop_all()
        db.create_all()

        created = TaskService.create_task("Tarea de prueba")
        assert created.id is not None

        ok_complete = TaskService.complete_task(created.id)
        assert ok_complete is True

        task = db.session.get(Task, created.id)
        assert task.hecho is True

        ok_update, _ = TaskService.update_task(created.id, "Texto actualizado")
        assert ok_update is True

        ok_delete = TaskService.delete_task(created.id)
        assert ok_delete is True
        assert db.session.get(Task, created.id) is None
