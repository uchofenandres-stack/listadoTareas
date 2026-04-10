from datetime import UTC, datetime, timedelta

from sqlalchemy import func

from app.extensions import db
from app.models.task import Task


class TaskService:
    @staticmethod
    def list_tasks(status="all", search=None):
        query = Task.query
        if status == "pending":
            query = query.filter_by(hecho=False)
        elif status == "done":
            query = query.filter_by(hecho=True)
        if search:
            query = query.filter(Task.texto.ilike(f"%{search}%"))
        return query.order_by(Task.hecho.asc(), Task.created_at.desc()).all()

    @staticmethod
    def create_task(texto):
        text = (texto or "").strip()
        if not text:
            raise ValueError("El texto de la tarea es obligatorio.")
        if len(text) > 255:
            raise ValueError("El texto no puede superar 255 caracteres.")
        task = Task(texto=text)
        db.session.add(task)
        db.session.commit()
        return task

    @staticmethod
    def get_task(task_id):
        return db.session.get(Task, task_id)

    @staticmethod
    def complete_task(task_id):
        task = TaskService.get_task(task_id)
        if not task:
            return False
        task.hecho = True
        task.completed_at = datetime.now(UTC)
        db.session.commit()
        return True

    @staticmethod
    def reopen_task(task_id):
        task = TaskService.get_task(task_id)
        if not task:
            return False
        task.hecho = False
        task.completed_at = None
        db.session.commit()
        return True

    @staticmethod
    def update_task(task_id, texto):
        task = TaskService.get_task(task_id)
        if not task:
            return False, "Tarea no encontrada."
        text = (texto or "").strip()
        if not text:
            return False, "El texto de la tarea es obligatorio."
        if len(text) > 255:
            return False, "El texto no puede superar 255 caracteres."
        task.texto = text
        db.session.commit()
        return True, "Tarea actualizada."

    @staticmethod
    def delete_task(task_id):
        task = TaskService.get_task(task_id)
        if not task:
            return False
        db.session.delete(task)
        db.session.commit()
        return True

    @staticmethod
    def dashboard_metrics(days=30):
        total = Task.query.count()
        done = Task.query.filter_by(hecho=True).count()
        pending = total - done
        completion_rate = round((done / total * 100), 2) if total else 0

        since = datetime.now(UTC) - timedelta(days=days)
        daily_rows = (
            db.session.query(func.cast(Task.created_at, db.Date).label("day"), func.count())
            .filter(Task.created_at >= since)
            .group_by(func.cast(Task.created_at, db.Date))
            .order_by(func.cast(Task.created_at, db.Date))
            .all()
        )
        daily_created = [{"day": str(row[0]), "count": row[1]} for row in daily_rows]

        return {
            "total": total,
            "done": done,
            "pending": pending,
            "completion_rate": completion_rate,
            "daily_created": daily_created,
        }
