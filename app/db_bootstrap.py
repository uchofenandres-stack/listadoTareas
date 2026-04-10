import os

import pyodbc


def _sql_escape_name(name):
    return (name or "").replace("]", "]]")


def create_database_if_missing():
    server = os.getenv("DB_HOST", "localhost")
    database = os.getenv("DB_NAME", "gestor_tareas")
    user = os.getenv("DB_USER", "andres")
    password = os.getenv("DB_PASSWORD", "andres19")
    driver = os.getenv("DB_DRIVER", "ODBC Driver 17 for SQL Server")
    trusted = os.getenv("DB_TRUSTED_CONNECTION", "false").lower() in ("1", "true", "yes")

    if trusted:
        conn_str = (
            f"DRIVER={{{driver}}};"
            f"SERVER={server};"
            "DATABASE=master;"
            "Trusted_Connection=yes;"
            "TrustServerCertificate=yes;"
        )
    else:
        conn_str = (
            f"DRIVER={{{driver}}};"
            f"SERVER={server};"
            "DATABASE=master;"
            f"UID={user};"
            f"PWD={password};"
            "TrustServerCertificate=yes;"
        )

    safe_db_name = _sql_escape_name(database)
    create_sql = f"IF DB_ID(N'{database}') IS NULL CREATE DATABASE [{safe_db_name}]"

    connection = pyodbc.connect(conn_str, autocommit=True)
    try:
        cursor = connection.cursor()
        cursor.execute(create_sql)
    finally:
        connection.close()
