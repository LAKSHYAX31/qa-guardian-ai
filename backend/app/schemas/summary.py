from pydantic import BaseModel


class SummaryResponse(BaseModel):
    totalLogs: int
    parsedEvents: int
    failedEvents: int