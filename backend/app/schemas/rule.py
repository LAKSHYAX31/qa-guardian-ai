from pydantic import BaseModel


class RuleConfig(BaseModel):
    id: str
    type: str
    trigger_event: str
    required_event: str
    message: str
