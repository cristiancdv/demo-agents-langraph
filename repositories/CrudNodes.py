from sqlalchemy import select
from db.configDb import SessionLocal
from models.nodes import Nodes
from schemas.NodeSchema import NodeSchema


class CrudNodes:

    def __init__(self):
        self.db = SessionLocal()

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        self.db.close()

    def get_all(self):
        data = []
        try:
            stmt = select(Nodes)
            result = self.db.execute(stmt)
            data = result.scalars().all()
        except Exception as e:
            print(f"Error al obtener todas las validaciones: {e}")

        return [NodeSchema.model_validate(node) for node in data]

    def get_by(self, **kwargs):
        data = None
        try:
            stmt = select(Nodes).filter_by(**kwargs)
            data = self.db.execute(stmt).scalars().first()
        except Exception as e:
            print(f"Error al obtener la validación {id}: {e}")
        return NodeSchema.model_validate(data)

    def get_by_ids(self, ids: list[int]):
        try:
            stmt = select(Nodes).where(Nodes.id.in_(ids))
            result = self.db.execute(stmt).scalars().all()
            return [NodeSchema.model_validate(row) for row in result]
        except Exception as e:
            print(f"Error al obtener nodos por IDs: {e}")
            return []
