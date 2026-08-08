from dataclasses import dataclass
from typing import Dict


@dataclass
class Event:
    name: str
    raw_log: str
    attributes: Dict[str, str]
