import unittest

from app.api.analyze import analyze
from app.schemas.analysis import AnalyzeRequest


class TestAnalyzeAPI(unittest.TestCase):

    def test_analyze_endpoint_missing_event_violation(self):
        request = AnalyzeRequest(
            buildId="build-101",
            game="Blackjack",
            environment="staging",
            logs=["<split amount='10'/>"]
        )

        response = analyze(request)

        self.assertEqual(response.status, "accepted")
        self.assertEqual(response.buildId, "build-101")
        self.assertEqual(response.summary.totalLogs, 1)
        self.assertEqual(response.summary.parsedEvents, 1)
        self.assertEqual(response.summary.failedEvents, 0)
        self.assertEqual(len(response.events), 1)
        self.assertEqual(response.events[0].name, "split")
        self.assertEqual(len(response.violations), 1)
        self.assertEqual(response.violations[0].rule, "MissingEvent")
        self.assertEqual(response.violations[0].message, "Split detected without BetCategory.")

    def test_analyze_endpoint_no_violations_when_bet_category_present(self):
        request = AnalyzeRequest(
            buildId="build-102",
            game="Blackjack",
            environment="staging",
            logs=["<split amount='10'/>", "<betCategory name='main'/>"]
        )

        response = analyze(request)

        self.assertEqual(response.status, "accepted")
        self.assertEqual(response.buildId, "build-102")
        self.assertEqual(response.summary.totalLogs, 2)
        self.assertEqual(response.summary.parsedEvents, 2)
        self.assertEqual(len(response.violations), 0)

    def test_analyze_endpoint_no_violations_when_no_split(self):
        request = AnalyzeRequest(
            buildId="build-103",
            game="Poker",
            environment="production",
            logs=["<deal card='Ace'/>", "<fold/>"]
        )

        response = analyze(request)

        self.assertEqual(response.status, "accepted")
        self.assertEqual(response.buildId, "build-103")
        self.assertEqual(response.summary.totalLogs, 2)
        self.assertEqual(len(response.violations), 0)


if __name__ == "__main__":
    unittest.main()
