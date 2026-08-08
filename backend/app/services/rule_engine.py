from app.models.timeline import Timeline
from app.models.violation import Violation


class RuleEngine:

    def validate(self, timeline: Timeline):

        violations = []

        names = [event.name for event in timeline]

        if "split" in names and "betCategory" not in names:

            violations.append(

                Violation(
                    rule="MissingEvent",
                    message="Split detected without BetCategory."
                )

            )

        return violations
