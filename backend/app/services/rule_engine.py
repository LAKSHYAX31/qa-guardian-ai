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
                    self.rules = [RuleConfig(**item) for item in data]
            else:
                self.rules = []

    def validate(self, timeline: Timeline) -> List[Violation]:
        violations = []
        names = [event.name for event in timeline]

        for rule in self.rules:
            if rule.type == "missing_event":
                if rule.trigger_event in names and rule.required_event not in names:
                    violations.append(
                        Violation(
                            rule=rule.id,
                            message=rule.message,
                        )
                    )

        return violations

