from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker
from models.base import Base
from models import connections, description, nodes, prompts, validations
from settings.settings import DB_CONNECTION_STRING, DB_SCHEMA


# Database
engine = create_engine(DB_CONNECTION_STRING)
with engine.connect() as connection:
    connection.execute(text(f"SET search_path TO {DB_SCHEMA}"))

# Crear las tablas si no existen
SessionLocal = sessionmaker(bind=engine)


def get_db():
    """Provides a database session.

    This function creates a database session and ensures it's closed after use.
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def create_tables_handler():
    """Function Create Tables with folder class models"""
    try:
        print
        # Crear tablas si no existen
        Base.metadata.create_all(engine)
        print("Tablas creadas con éxito.")

    except Exception as e:
        print(f"Error durante la inicialización de la base de datos: {e}")
