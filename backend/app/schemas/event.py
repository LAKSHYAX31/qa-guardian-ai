from pydantic import BaseModel
from typing import Dict, Any


class EventResponse(BaseModel):
    name: str
    rawLog: str
    attributes: Dict[str, Any]
