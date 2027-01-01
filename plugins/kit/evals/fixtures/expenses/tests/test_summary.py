import unittest

from summary import show, summary

EXPENSES = [
    {"date": "2026-05-04", "concept": "Paper", "amount": "12.00"},
    {"date": "2026-05-19", "concept": "Taxi", "amount": "18.50"},
    {"date": "2026-06-02", "concept": "Lunch", "amount": "9.00"},
]


class SummaryTest(unittest.TestCase):
    def test_the_total_only_counts_the_month(self):
        self.assertIn("Total: 30.50", show(summary(EXPENSES, "2026-05")))


if __name__ == "__main__":
    unittest.main()
