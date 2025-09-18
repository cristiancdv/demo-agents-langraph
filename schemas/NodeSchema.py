from pydantic import BaseModel, ConfigDict
from typing import Optional


class NodeSchema(BaseModel):
    id: int
    name: str
    type: Optional[str]
    order: Optional[int]
    prompt_id: Optional[int]
    expression: Optional[str]
    active: Optional[bool]

    model_config = ConfigDict(from_attributes=True)
