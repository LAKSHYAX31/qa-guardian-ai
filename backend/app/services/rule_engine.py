import json
from pathlib import Path
from typing import List, Optional

from app.models.timeline import Timeline
from app.models.violation import Violation
from app.schemas.rule import RuleConfig


class RuleEngine:

    def __init__(
        self,
        rules: Optional[List[RuleConfig]] = None,
        rules_file: Optional[Path | str] = None,
    ):
        if rules is not None:
            self.rules = rules
        else:
            file_path = (
                Path(rules_file)
                if rules_file
                else Path(__file__).parent.parent / "rules" / "rules.json"
            )

            if file_path.exists():
                with open(file_path, "r", encoding="utf-8") as f:
                    data = json.load(f)

                self.rules = [
                    RuleConfig(**item)
                    for item in data
                ]
            else:
                self.rules = []

    def validate(self, timeline: Timeline) -> List[Violation]:
        violations = []

        names = [event.name for event in timeline]

        for rule in self.rules:

            if rule.type == "missing_event":
                if (
                    rule.trigger_event in names
                    and rule.required_event not in names
                ):
                    violations.append(
                        Violation(
                            rule=rule.id,
                            message=rule.message,
                        )
                    )

            elif rule.type == "event_order":
                self._validate_event_order(
                    timeline,
                    rule,
                    violations,
                )

        return violations

    def _validate_event_order(
        self,
        timeline: Timeline,
        rule: RuleConfig,
        violations: List[Violation],
    ):
        if not rule.first_event or not rule.second_event:
            return

        first_index = None
        second_index = None

        for index, event in enumerate(timeline):
            if event.name == rule.first_event and first_index is None:
                first_index = index

            if event.name == rule.second_event and second_index is None:
                second_index = index

        if first_index is None or second_index is None:
            return

        if first_index > second_index:
            violations.append(
                Violation(
                    rule=rule.id,
                    message=rule.message,
                )
            )