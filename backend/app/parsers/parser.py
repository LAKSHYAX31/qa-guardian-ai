import json
import re
import xml.etree.ElementTree as ET
from typing import Any, Dict, List, Optional

from app.models.event import Event


class LogParser:

    TIMESTAMP_PATTERN = re.compile(
        r"^(?P<timestamp>\d{4}-\d{2}-\d{2} "
        r"\d{2}:\d{2}:\d{2},\d{3})\s*\|\s*(?P<payload>.*)$"
    )

    def parse(self, logs: List[str]) -> List[Event]:
        events = []

        for raw_log in logs:
            event = self._parse_log(raw_log)

            if event is not None:
                events.append(event)

        return events

    def _parse_log(self, raw_log: str) -> Optional[Event]:
        raw_log = raw_log.strip()

        if not raw_log:
            return None

        timestamp, payload = self._extract_timestamp(raw_log)

        # JSON socket event
        json_event = self._parse_json(payload, raw_log, timestamp)

        if json_event is not None:
            return json_event

        # XML event
        xml_event = self._parse_xml(payload, raw_log, timestamp)

        if xml_event is not None:
            return xml_event

        # Unknown/application log.
        # Don't crash the entire analysis pipeline.
        return None

    def _extract_timestamp(self, raw_log: str):
        match = self.TIMESTAMP_PATTERN.match(raw_log)

        if match:
            return match.group("timestamp"), match.group("payload").strip()

        return None, raw_log

    def _parse_json(
        self,
        payload: str,
        raw_log: str,
        timestamp: Optional[str],
    ) -> Optional[Event]:

        try:
            data = json.loads(payload)
        except json.JSONDecodeError:
            return None

        if not isinstance(data, dict) or not data:
            return None

        # Socket messages normally have one top-level event name.
        event_name = next(iter(data))

        event_data = data[event_name]

        if isinstance(event_data, dict):
            attributes: Dict[str, Any] = dict(event_data)
        else:
            attributes = {"value": event_data}

        sequence = self._extract_sequence(attributes)

        return Event(
            name=event_name,
            raw_log=raw_log,
            attributes=attributes,
            timestamp=timestamp,
            sequence=sequence,
            format="json",
        )

    def _parse_xml(
        self,
        payload: str,
        raw_log: str,
        timestamp: Optional[str],
    ) -> Optional[Event]:

        try:
            root = ET.fromstring(payload)
        except ET.ParseError:
            return None

        # For a simple event such as:
        # <split/>
        #
        # root.tag == "split"
        #
        # For wrapped commands:
        # <command><decision .../></command>
        #
        # use the first meaningful child.

        event_element = root

        if root.tag == "command":
            for child in root.iter():
                if child is not root:
                    event_element = child
                    break

        attributes = dict(event_element.attrib)

        sequence = self._extract_sequence(attributes)

        return Event(
            name=event_element.tag,
            raw_log=raw_log,
            attributes=attributes,
            timestamp=timestamp,
            sequence=sequence,
            format="xml",
        )

    @staticmethod
    def _extract_sequence(attributes: Dict[str, Any]) -> Optional[int]:
        value = attributes.get("seq")

        if value is None:
            return None

        try:
            return int(value)
        except (TypeError, ValueError):
            return None