from app.parsers.parser import LogParser
from app.schemas.violation import ViolationResponse
from app.models.analysis_result import AnalysisResult
from app.services.timeline_builder import TimelineBuilder
from app.services.rule_engine import RuleEngine
from app.schemas.analysis import AnalyzeRequest, AnalyzeResponse
from app.schemas.summary import SummaryResponse
from app.schemas.event import EventResponse


class AnalysisService:

    def __init__(self):
        self.parser = LogParser()
        self.timeline_builder = TimelineBuilder()
        self.rule_engine = RuleEngine()

    def analyze(self, request: AnalyzeRequest):
        
        events = self.parser.parse(request.logs)
        timeline = self.timeline_builder.build(events)

        violations = self.rule_engine.validate(timeline)

        result = AnalysisResult(
            build_id=request.buildId,
            game=request.game,
            environment=request.environment,
            events=events,
            parsed_events=len(events),
            failed_events=0,
            violations=violations
        )

        response_events = [
        EventResponse(
        name=e.name,
        rawLog=e.raw_log,
        attributes=e.attributes,
        timestamp=e.timestamp,
        sequence=e.sequence,
        format=e.format
    )
    for e in result.events
]
        response_violations = [
        ViolationResponse(
        rule=v.rule,
        message=v.message
    )
    for v in result.violations
]
        return AnalyzeResponse(
            status="accepted",
            buildId=result.build_id,
            summary=SummaryResponse(
                totalLogs=len(request.logs),
                parsedEvents=result.parsed_events,
                failedEvents=result.failed_events
            ),
            events=response_events,
            violations=response_violations
        )
        
        