from typing import Any, Dict, Optional

from pydantic import BaseModel


class EventResponse(BaseModel):
    name: str
    rawLog: str
    attributes: Dict[str, Any]

    timestamp: Optional[str] = None
    sequence: Optional[int] = None
    format: Optional[str] = None