from app.models.timeline import Timeline
from app.models.event import Event


class TimelineBuilder:

    def build(self, events: list[Event]) -> Timeline:
        timeline = Timeline()

        ordered_events = sorted(
            enumerate(events),
            key=self._sort_key
        )

        for _, event in ordered_events:
            timeline.add(event)

        return timeline

    @staticmethod
    def _sort_key(item: tuple[int, Event]):
        original_index, event = item

        # Sequence is the strongest ordering signal.
        if event.sequence is not None:
            return (
                0,
                event.sequence,
                original_index,
            )

        # Timestamp is the second-best ordering signal.
        if event.timestamp is not None:
            return (
                1,
                event.timestamp,
                original_index,
            )

        # Preserve original order when no metadata exists.
        return (
            2,
            original_index,
        )
