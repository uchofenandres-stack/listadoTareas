from flask import Blueprint, flash, redirect, render_template, request, url_for

from app.services.task_service import TaskService

tasks_bp = Blueprint("tasks", __name__)


@tasks_bp.route("/")
def index():
    status = request.args.get("status", "all")
    search = request.args.get("search", "").strip()
    tasks = TaskService.list_tasks(status=status, search=search)
    return render_template("tasks/index.html", tasks=tasks, status=status, search=search)


@tasks_bp.route("/tasks", methods=["POST"])
def create_task():
    try:
        TaskService.create_task(request.form.get("texto_tarea", ""))
        flash("Tarea creada correctamente.", "success")
    except ValueError as exc:
        flash(str(exc), "danger")
    return redirect(url_for("tasks.index"))


@tasks_bp.route("/tasks/<int:task_id>/complete", methods=["POST"])
def complete_task(task_id):
    if TaskService.complete_task(task_id):
        flash("Tarea marcada como completada.", "success")
    else:
        flash("No se encontro la tarea.", "warning")
    return redirect(url_for("tasks.index"))


@tasks_bp.route("/tasks/<int:task_id>/reopen", methods=["POST"])
def reopen_task(task_id):
    if TaskService.reopen_task(task_id):
        flash("Tarea reabierta.", "success")
    else:
        flash("No se encontro la tarea.", "warning")
    return redirect(url_for("tasks.index"))


@tasks_bp.route("/tasks/<int:task_id>/update", methods=["POST"])
def update_task(task_id):
    ok, message = TaskService.update_task(task_id, request.form.get("texto_tarea", ""))
    flash(message, "success" if ok else "danger")
    return redirect(url_for("tasks.index"))


@tasks_bp.route("/tasks/<int:task_id>/delete", methods=["POST"])
def delete_task(task_id):
    if TaskService.delete_task(task_id):
        flash("Tarea eliminada.", "success")
    else:
        flash("No se encontro la tarea.", "warning")
    return redirect(url_for("tasks.index"))
