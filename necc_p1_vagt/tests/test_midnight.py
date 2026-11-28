"""Tests for P1 day boundaries without connecting to Home Assistant."""
import sys
import unittest
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "app"))
from server import LOCAL_TZ, counter_at_midnight  # noqa: E402


class MidnightCounterTests(unittest.TestCase):
    def setUp(self):
        self.midnight = datetime(2026, 11, 28, tzinfo=LOCAL_TZ)

    def test_interpolates_observed_p1_samples(self):
        rows = [
            {"last_updated": "2026-11-27T22:59:55.944658+00:00", "state": "8021.561"},
            {"last_updated": "2026-11-27T23:00:05.886446+00:00", "state": "8021.570"},
        ]
        self.assertAlmostEqual(counter_at_midnight(rows, self.midnight), 8021.564671, places=5)
        self.assertGreater(counter_at_midnight(rows, self.midnight), 8021.507)

    def test_exact_midnight(self):
        rows = [{"last_updated": "2026-11-27T23:00:00+00:00", "state": "42"}]
        self.assertEqual(counter_at_midnight(rows, self.midnight), 42)

    def test_missing_boundary_remains_unknown(self):
        rows = [{"last_updated": "2026-11-27T22:59:55+00:00", "state": "10"}]
        self.assertIsNone(counter_at_midnight(rows, self.midnight))

    def test_long_history_gap_remains_unknown(self):
        rows = [
            {"last_updated": "2026-11-27T22:50:00+00:00", "state": "10"},
            {"last_updated": "2026-11-27T23:10:00+00:00", "state": "12"},
        ]
        self.assertIsNone(counter_at_midnight(rows, self.midnight))


if __name__ == "__main__":
    unittest.main()
