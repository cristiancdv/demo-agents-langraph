from sqlalchemy import select
from db.configDb import SessionLocal
from models.validations import Validations
from schemas.ValidationSchema import ValidationSchema


class CrudValidations:

    def __init__(self):
        self.db = SessionLocal()

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        self.db.close()

    def get_all(self):
        data = []
        try:
            stmt = select(Validations)
            result = self.db.execute(stmt)
            data = result.scalars().all()
        except Exception as e:
            print(f"Error al obtener todas las validaciones: {e}")

        return [ValidationSchema.model_validate(valid) for valid in data]

    def get_by(self, **kwargs):
        data = None
        try:
            stmt = select(Validations).filter_by(**kwargs)
            data = self.db.execute(stmt).scalars().first()
        except Exception as e:
            print(f"Error al obtener la validación {id}: {e}")

        return ValidationSchema.model_validate(data)
