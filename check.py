"""Run the reference checks for the fictional sample-counts.csv fixture."""

import csv
from collections import Counter
from pathlib import Path
import unittest


def daily_totals(rows):
    totals = Counter()
    seen = {}
    for record_id, date, count in rows:
        entry = (date, count)
        if record_id in seen:
            if seen[record_id] != entry:
                raise ValueError(f"Conflicting ID: {record_id}")
            continue
        seen[record_id] = entry
        totals[date] += count
    return dict(totals)


class DailyTotalsChecks(unittest.TestCase):
    def setUp(self):
        fixture = Path(__file__).with_name("sample-counts.csv")
        with fixture.open(newline="", encoding="utf-8") as source:
            self.rows = [
                (row["ID"], row["Date"], int(row["Count"]))
                for row in csv.DictReader(source)
            ]
        self.expected = {"2027-01-04": 80, "2027-01-05": 110}

    def test_original_rows_match_the_expected_totals(self):
        totals = daily_totals(self.rows)
        self.assertEqual(totals, self.expected)
        self.assertEqual(sum(totals.values()), 190)

    def test_identical_duplicate_leaves_totals_unchanged(self):
        self.assertEqual(daily_totals([*self.rows, self.rows[0]]), self.expected)

    def test_conflicting_duplicate_flags_a01(self):
        record_id, date, count = self.rows[0]
        conflict = (record_id, date, count + 1)
        with self.assertRaisesRegex(ValueError, "^Conflicting ID: A01$"):
            daily_totals([*self.rows, conflict])

    def test_two_runs_produce_the_same_two_totals(self):
        first = daily_totals(self.rows)
        second = daily_totals(self.rows)
        self.assertEqual(first, second)
        self.assertEqual(len(second), 2)


if __name__ == "__main__":
    unittest.main(verbosity=2)
