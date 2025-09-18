from sqlalchemy import Column, Integer, String, ForeignKey, Boolean
from sqlalchemy.orm import relationship

from settings.settings import DB_SCHEMA
from .base import Base


class Nodes(Base):
    __tablename__ = "nodes"
    __table_args__ = {"schema": DB_SCHEMA}

    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False, unique=True)
    type = Column(String)
    order = Column(Integer)

    prompt_id = Column(Integer, ForeignKey(f"{DB_SCHEMA}.prompts.id"))
    expression = Column(String)

    active = Column(Boolean, default=True)

    prompt = relationship("Prompt")
