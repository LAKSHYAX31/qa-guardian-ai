from pydantic import BaseModel


class ViolationResponse(BaseModel):
    rule: str
    message: str
