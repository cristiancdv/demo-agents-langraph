from pydantic import BaseModel, ConfigDict
from typing import Optional


class PromptSchema(BaseModel):
    id: int
    prompt: str
    language: Optional[str]

    model_config = ConfigDict(from_attributes=True)
