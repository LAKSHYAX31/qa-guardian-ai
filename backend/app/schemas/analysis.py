from pydantic import BaseModel
from app.schemas.violation import ViolationResponse
from app.schemas.event import EventResponse
from app.schemas.summary import SummaryResponse


class AnalyzeRequest(BaseModel):
    buildId: str
    game: str
    environment: str
    logs: list[str]


class AnalyzeResponse(BaseModel):
    status: str
    buildId: str

    summary: SummaryResponse

    events: list[EventResponse]

    violations: list[ViolationResponse]