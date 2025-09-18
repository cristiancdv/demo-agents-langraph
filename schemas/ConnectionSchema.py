from pydantic import BaseModel, ConfigDict
from typing import Optional


class ConnectionSchema(BaseModel):
    id: int
    origin_name: Optional[str]
    destine_name: Optional[str]
    condition: Optional[bool]

    model_config = ConfigDict(from_attributes=True)
