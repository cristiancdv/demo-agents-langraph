from sqlalchemy import Boolean, Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship

from settings.settings import DB_SCHEMA
from .base import Base


class Connections(Base):
    __tablename__ = "connections"
    __table_args__ = {"schema": DB_SCHEMA}

    id = Column(Integer, primary_key=True)
    origin_name = Column(
        String,
        ForeignKey(f"{DB_SCHEMA}.nodes.name"),
    )
    destine_name = Column(
        String,
        ForeignKey(f"{DB_SCHEMA}.nodes.name"),
    )
    condition = Column(Boolean)

    origin = relationship("Nodes", foreign_keys=[origin_name])
    destine = relationship("Nodes", foreign_keys=[destine_name])
