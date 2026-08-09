from typing import Optional

from pydantic import BaseModel


class RuleConfig(BaseModel):
    id: str
    type: str
    message: str

    trigger_event: Optional[str] = None
    required_event: Optional[str] = None

    first_event: Optional[str] = None
    second_event: Optional[str] = None