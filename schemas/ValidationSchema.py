from pydantic import BaseModel, ConfigDict


class ValidationSchema(BaseModel):
    id: int
    name: str
    rules: str

    model_config = ConfigDict(from_attributes=True)
