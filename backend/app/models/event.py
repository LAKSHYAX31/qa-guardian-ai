from dataclasses import dataclass, field
from typing import Any, Dict, Optional


@dataclass
class Event:
    name: str
    raw_log: str
    attributes: Dict[str, Any] = field(default_factory=dict)
    timestamp: Optional[str] = None
    sequence: Optional[int] = None
    format: Optional[str] = None