import xml.etree.ElementTree as ET

from app.models.event import Event


class LogParser:

    def parse(self, logs: list[str]) -> list[Event]:

        events = []

        for log in logs:

            try:

                root = ET.fromstring(log)

                event = Event(

                    name=root.tag,

                    raw_log=log,

                    attributes=root.attrib

                )

            except Exception:

                event = Event(

                    name="Unknown",

                    raw_log=log,

                    attributes={}

                )

            events.append(event)

        return events
