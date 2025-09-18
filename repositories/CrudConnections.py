from sqlalchemy import select
from db.configDb import SessionLocal
from models.connections import Connections
from schemas.ConnectionSchema import ConnectionSchema


class CrudConnections:

    def __init__(self):
        self.db = SessionLocal()

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        self.db.close()

    def get_all(self):
        data = []
        try:
            stmt = select(Connections).order_by(Connections.id)
            result = self.db.execute(stmt)
            data = result.scalars().all()
        except Exception as e:
            print(f"Error al obtener todas las validaciones: {e}")
            return []

        return [ConnectionSchema.model_validate(node) for node in data]

    def get_by(self, **kwargs):
        data = None
        try:
            stmt = select(Connections).filter_by(**kwargs)
            data = self.db.execute(stmt).scalars().first()
        except Exception as e:
            print(f"Error al obtener la validación {id}: {e}")

        return ConnectionSchema.model_validate(data)
