import os

from flask import Flask
from dotenv import load_dotenv
from sqlalchemy.exc import SQLAlchemyError

from .config import Config, build_sql_server_uri
from .db_bootstrap import create_database_if_missing
from .extensions import db

def create_app(test_config=None):
    load_dotenv()
    app = Flask(__name__)
    app.config.from_object(Config)
    app.config["SECRET_KEY"] = os.getenv("SECRET_KEY", app.config.get("SECRET_KEY"))
    app.config["SQLALCHEMY_DATABASE_URI"] = build_sql_server_uri()
    if test_config:
        app.config.update(test_config)

    db.init_app(app)

    from .blueprints.dashboard.routes import dashboard_bp
    from .blueprints.tasks.routes import tasks_bp
    from .models.task import Task

    app.register_blueprint(tasks_bp)
    app.register_blueprint(dashboard_bp)

    with app.app_context():
        try:
            # Ensure SQL Server database exists before creating ORM tables.
            if app.config.get("SQLALCHEMY_DATABASE_URI", "").startswith("mssql+pyodbc://"):
                create_database_if_missing()
            db.create_all()
        except SQLAlchemyError as exc:
            app.logger.warning("No se pudieron crear tablas automaticamente: %s", exc)
        except Exception as exc:
            app.logger.warning("No se pudo inicializar base de datos SQL Server: %s", exc)
    return app
