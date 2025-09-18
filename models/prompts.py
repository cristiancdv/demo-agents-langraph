from sqlalchemy import Column, Integer, Text, String

from settings.settings import DB_SCHEMA
from .base import Base


class Prompt(Base):
    __tablename__ = "prompts"
    __table_args__ = {"schema": DB_SCHEMA}

    id = Column(Integer, primary_key=True)
    prompt = Column(Text, nullable=False)
    language = Column(String, default="es")
