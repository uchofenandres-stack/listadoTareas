from dotenv import load_dotenv
from sqlalchemy import text

from app import create_app
from app.db_bootstrap import create_database_if_missing
from app.extensions import db


def main():
    load_dotenv()
    create_database_if_missing()
    app = create_app()
    with app.app_context():
        db.create_all()
        db.session.execute(text("SELECT 1"))
        db.session.commit()
    print("Base de datos y tablas listas.")


if __name__ == "__main__":
    main()
