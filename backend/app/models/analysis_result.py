from dataclasses import dataclass, field
from app.models.violation import Violation
from app.models.event import Event


@dataclass
class AnalysisResult:

    build_id: str

    game: str

    environment: str

    events: list[Event] = field(default_factory=list)

    parsed_events: int = 0

    failed_events: int = 0
    violations: list[Violation] = field(default_factory=list)