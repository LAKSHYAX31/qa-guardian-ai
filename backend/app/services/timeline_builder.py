from app.models.timeline import Timeline
from app.models.event import Event


class TimelineBuilder:

    def build(self, events: list[Event]) -> Timeline:
        timeline = Timeline()

        for event in events:
            timeline.add(event)

        return timeline
