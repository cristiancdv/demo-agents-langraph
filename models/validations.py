from sqlalchemy import Column, Integer, String, Text

from settings.settings import DB_SCHEMA
from .base import Base


class Validations(Base):
    __tablename__ = "validations"
    __table_args__ = {"schema": DB_SCHEMA}

    id = Column(Integer, primary_key=True)
    name = Column(String)
    rules = Column(Text, nullable=False)
