import csv
from io import StringIO

from flask import Blueprint, Response, render_template, request

from app.services.task_service import TaskService

dashboard_bp = Blueprint("dashboard", __name__)


@dashboard_bp.route("/dashboard")
def dashboard():
    days = request.args.get("days", default=30, type=int)
    metrics = TaskService.dashboard_metrics(days=days)
    tasks = TaskService.list_tasks(status="all")
    return render_template("dashboard/index.html", metrics=metrics, tasks=tasks, days=days)


@dashboard_bp.route("/reports/tasks.csv")
def tasks_csv():
    status = request.args.get("status", "all")
    search = request.args.get("search", "").strip()
    tasks = TaskService.list_tasks(status=status, search=search)

    output = StringIO()
    writer = csv.writer(output)
    writer.writerow(["id", "texto", "hecho", "created_at", "completed_at", "updated_at"])
    for task in tasks:
        writer.writerow(
            [
                task.id,
                task.texto,
                "si" if task.hecho else "no",
                task.created_at.isoformat() if task.created_at else "",
                task.completed_at.isoformat() if task.completed_at else "",
                task.updated_at.isoformat() if task.updated_at else "",
            ]
        )

    csv_content = output.getvalue()
    output.close()
    return Response(
        csv_content,
        mimetype="text/csv",
        headers={"Content-Disposition": "attachment; filename=tareas.csv"},
    )
