import unittest

from app.models.event import Event
from app.models.timeline import Timeline
from app.schemas.rule import RuleConfig
from app.services.rule_engine import RuleEngine


class TestRuleEngine(unittest.TestCase):

    def setUp(self):
        self.rule_engine = RuleEngine()

    def test_split_without_bet_category_returns_one_missing_event_violation(self):
        timeline = Timeline()
        timeline.add(
            Event(
                name="split",
                raw_log="<split/>",
                attributes={}
            )
        )

        violations = self.rule_engine.validate(timeline)

        self.assertEqual(len(violations), 1)
        self.assertEqual(violations[0].rule, "MissingEvent")
        self.assertEqual(
            violations[0].message,
            "Split detected without BetCategory."
        )

    def test_split_with_bet_category_returns_zero_violations(self):
        timeline = Timeline()

        timeline.add(
            Event(
                name="split",
                raw_log="<split/>",
                attributes={}
            )
        )

        timeline.add(
            Event(
                name="betCategory",
                raw_log="<betCategory/>",
                attributes={}
            )
        )

        violations = self.rule_engine.validate(timeline)

        self.assertEqual(len(violations), 0)

    def test_no_split_returns_zero_violations(self):
        timeline = Timeline()

        timeline.add(
            Event(
                name="deal",
                raw_log="<deal/>",
                attributes={}
            )
        )

        violations = self.rule_engine.validate(timeline)

        self.assertEqual(len(violations), 0)

    def test_custom_missing_event_rule_configuration(self):
        custom_rule = RuleConfig(
            id="MissingKYC",
            type="missing_event",
            trigger_event="deposit",
            required_event="kycCheck",
            message="Deposit detected without KYC check."
        )

        custom_engine = RuleEngine(rules=[custom_rule])

        timeline_failing = Timeline()

        timeline_failing.add(
            Event(
                name="deposit",
                raw_log="<deposit/>",
                attributes={}
            )
        )

        violations_failing = custom_engine.validate(
            timeline_failing
        )

        self.assertEqual(len(violations_failing), 1)
        self.assertEqual(
            violations_failing[0].rule,
            "MissingKYC"
        )
        self.assertEqual(
            violations_failing[0].message,
            "Deposit detected without KYC check."
        )

        timeline_passing = Timeline()

        timeline_passing.add(
            Event(
                name="deposit",
                raw_log="<deposit/>",
                attributes={}
            )
        )

        timeline_passing.add(
            Event(
                name="kycCheck",
                raw_log="<kycCheck/>",
                attributes={}
            )
        )

        violations_passing = custom_engine.validate(
            timeline_passing
        )

        self.assertEqual(len(violations_passing), 0)

    def test_bet_before_cardinc_returns_zero_violations(self):
        rules = [
            RuleConfig(
                id="BetBeforeCardInc",
                type="event_order",
                first_event="bet",
                second_event="cardinc",
                message="Bet must occur before cardinc.",
            )
        ]

        engine = RuleEngine(rules=rules)

        timeline = Timeline()

        timeline.add(
            Event(
                name="bet",
                raw_log="<bet/>",
                attributes={}
            )
        )

        timeline.add(
            Event(
                name="cardinc",
                raw_log="<cardinc/>",
                attributes={}
            )
        )

        violations = engine.validate(timeline)

        self.assertEqual(len(violations), 0)

    def test_cardinc_before_bet_returns_violation(self):
        rules = [
            RuleConfig(
                id="BetBeforeCardInc",
                type="event_order",
                first_event="bet",
                second_event="cardinc",
                message="Bet must occur before cardinc.",
            )
        ]

        engine = RuleEngine(rules=rules)

        timeline = Timeline()

        timeline.add(
            Event(
                name="cardinc",
                raw_log="<cardinc/>",
                attributes={}
            )
        )

        timeline.add(
            Event(
                name="bet",
                raw_log="<bet/>",
                attributes={}
            )
        )

        violations = engine.validate(timeline)

        self.assertEqual(len(violations), 1)
        self.assertEqual(
            violations[0].rule,
            "BetBeforeCardInc"
        )
        self.assertEqual(
            violations[0].message,
            "Bet must occur before cardinc."
        )


if __name__ == "__main__":
    unittest.main()
