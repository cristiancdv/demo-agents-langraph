from pydantic import BaseModel, ConfigDict
from typing import Optional


class DescriptionSchema(BaseModel):
    id: int
    name: str
    content: str
    language: Optional[str]

    model_config = ConfigDict(from_attributes=True)
