from sqlalchemy import Column, Integer, Text, String

from settings.settings import DB_SCHEMA
from .base import Base


class Descriptions(Base):
    __tablename__ = "descriptions"
    __table_args__ = {"schema": DB_SCHEMA}

    id = Column(Integer, primary_key=True)
    name = Column(String)
    content = Column(Text)
    language = Column(String, default="es")
