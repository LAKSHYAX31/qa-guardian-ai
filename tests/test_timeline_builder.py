import unittest

from app.models.event import Event
from app.services.timeline_builder import TimelineBuilder


class TestTimelineBuilder(unittest.TestCase):

    def setUp(self):
        self.builder = TimelineBuilder()

    def test_events_are_sorted_by_sequence(self):
        events = [
            Event(
                name="cardinc",
                raw_log="cardinc",
                sequence=32,
            ),
            Event(
                name="bet",
                raw_log="bet",
                sequence=28,
            ),
            Event(
                name="startDealing",
                raw_log="startDealing",
                sequence=30,
            ),
        ]

        timeline = self.builder.build(events)

        self.assertEqual(
            [event.name for event in timeline],
            [
                "bet",
                "startDealing",
                "cardinc",
            ],
        )

    def test_timestamp_is_used_when_sequence_is_missing(self):
        events = [
            Event(
                name="cardinc",
                raw_log="cardinc",
                timestamp="2026-08-08 19:03:51,000",
            ),
            Event(
                name="bet",
                raw_log="bet",
                timestamp="2026-08-08 19:03:50,000",
            ),
        ]

        timeline = self.builder.build(events)

        self.assertEqual(
            [event.name for event in timeline],
            [
                "bet",
                "cardinc",
            ],
        )

    def test_original_order_is_preserved_without_metadata(self):
        events = [
            Event(
                name="first",
                raw_log="first",
            ),
            Event(
                name="second",
                raw_log="second",
            ),
            Event(
                name="third",
                raw_log="third",
            ),
        ]

        timeline = self.builder.build(events)

        self.assertEqual(
            [event.name for event in timeline],
            [
                "first",
                "second",
                "third",
            ],
        )

    def test_sequence_takes_priority_over_timestamp(self):
        events = [
            Event(
                name="cardinc",
                raw_log="cardinc",
                sequence=32,
                timestamp="2026-08-08 19:03:50,000",
            ),
            Event(
                name="bet",
                raw_log="bet",
                sequence=28,
                timestamp="2026-08-08 19:03:51,000",
            ),
        ]

        timeline = self.builder.build(events)

        self.assertEqual(
            [event.name for event in timeline],
            [
                "bet",
                "cardinc",
            ],
        )


if __name__ == "__main__":
    unittest.main()
