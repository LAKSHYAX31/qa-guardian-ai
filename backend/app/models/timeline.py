from dataclasses import dataclass, field

from app.models.event import Event


@dataclass
class Timeline:

    events: list[Event] = field(default_factory=list)

    def add(self, event: Event):
        self.events.append(event)

    def __iter__(self):
        return iter(self.events)

    def __len__(self):
        return len(self.events)
