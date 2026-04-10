import os
from urllib.parse import quote_plus


def build_sql_server_uri():
    database_url = os.getenv("DATABASE_URL")
    if database_url:
        return database_url

    server = os.getenv("DB_HOST", "localhost")
    database = os.getenv("DB_NAME", "gestor_tareas")
    user = os.getenv("DB_USER", "andres")
    password = os.getenv("DB_PASSWORD", "andres 19")
    driver = os.getenv("DB_DRIVER", "ODBC Driver 17 for SQL Server")
    trusted = os.getenv("DB_TRUSTED_CONNECTION", "false").lower() in ("1", "true", "yes")

    if trusted:
        conn_str = (
            f"DRIVER={{{driver}}};"
            f"SERVER={server};"
            f"DATABASE={database};"
            "Trusted_Connection=yes;"
            "TrustServerCertificate=yes;"
        )
    else:
        conn_str = (
            f"DRIVER={{{driver}}};"
            f"SERVER={server};"
            f"DATABASE={database};"
            f"UID={user};"
            f"PWD={password};"
            "TrustServerCertificate=yes;"
        )
    return f"mssql+pyodbc:///?odbc_connect={quote_plus(conn_str)}"


class Config:
    SECRET_KEY = os.getenv("SECRET_KEY", "dev-secret-key-change-me")
    SQLALCHEMY_DATABASE_URI = build_sql_server_uri()
    SQLALCHEMY_TRACK_MODIFICATIONS = False
