from sqlalchemy import select
from db.configDb import SessionLocal
from models.description import Descriptions
from schemas.DescriptionSchema import DescriptionSchema


class CrudDescriptions:

    def __init__(self):
        self.db = SessionLocal()

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        self.db.close()

    def get_all(self):
        data = []
        try:
            stmt = select(Descriptions)
            result = self.db.execute(stmt)
            data = result.scalars().all()
        except Exception as e:
            print(f"Error al obtener todas las validaciones: {e}")

        return [DescriptionSchema.model_validate(desc) for desc in data]

    def get_by(self, **kwargs):
        data = None
        try:
            stmt = select(Descriptions).filter_by(**kwargs)
            data = self.db.execute(stmt).scalars().first()
        except Exception as e:
            print(f"Error al obtener la validación {id}: {e}")

        return DescriptionSchema.model_validate(data)
