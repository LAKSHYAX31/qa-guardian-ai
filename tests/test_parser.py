import unittest

from app.parsers.parser import LogParser


class TestLogParser(unittest.TestCase):

    def setUp(self):
        self.parser = LogParser()

    def test_simple_xml_event(self):
        events = self.parser.parse([
            '<split/>'
        ])

        self.assertEqual(len(events), 1)
        self.assertEqual(events[0].name, "split")
        self.assertEqual(events[0].format, "xml")

    def test_xml_attributes(self):
        events = self.parser.parse([
            '<cards rank="A" suit="Spade"/>'
        ])

        self.assertEqual(events[0].name, "cards")
        self.assertEqual(events[0].attributes["rank"], "A")
        self.assertEqual(events[0].attributes["suit"], "Spade")

    def test_json_socket_event(self):
        logs = [
            '{"cardinc":{"seat":"1","game":"11009602205","seq":"32"}}'
        ]

        events = self.parser.parse(logs)

        self.assertEqual(len(events), 1)
        self.assertEqual(events[0].name, "cardinc")
        self.assertEqual(events[0].format, "json")
        self.assertEqual(events[0].sequence, 32)

    def test_json_attributes(self):
        logs = [
            '{"bet":{"seat":"4","amount":"10","betCategory":"MAIN","seq":"28"}}'
        ]

        events = self.parser.parse(logs)

        event = events[0]

        self.assertEqual(event.name, "bet")
        self.assertEqual(event.attributes["seat"], "4")
        self.assertEqual(event.attributes["amount"], "10")
        self.assertEqual(event.attributes["betCategory"], "MAIN")

    def test_json_timestamp(self):
        logs = [
            '2026-08-08 18:53:50,351 | '
            '{"cardinc":{"seat":"1","game":"11009602205","seq":"32"}}'
        ]

        events = self.parser.parse(logs)

        self.assertEqual(
            events[0].timestamp,
            "2026-08-08 18:53:50,351"
        )

        self.assertEqual(events[0].sequence, 32)

    def test_malformed_json_does_not_crash(self):
        events = self.parser.parse([
            '{"cardinc":{"seat":"1"'
        ])

        self.assertEqual(events, [])

    def test_empty_log(self):
        events = self.parser.parse([""])

        self.assertEqual(events, [])


if __name__ == "__main__":
    unittest.main()