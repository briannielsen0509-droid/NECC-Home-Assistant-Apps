"""Tests for P1 day boundaries without connecting to Home Assistant."""
import sys
import unittest
from datetime import datetime, timedelta
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "app"))
import server  # noqa: E402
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

    def test_daily_cost_excludes_energy_before_midnight(self):
        midnight = datetime.now(LOCAL_TZ).replace(hour=0, minute=0, second=0, microsecond=0)
        before = midnight - timedelta(seconds=5)
        after = midnight + timedelta(seconds=5)
        rows = [
            {"last_updated": before.isoformat(), "state": "10"},
            {"last_updated": after.isoformat(), "state": "20"},
        ]
        counter = {"state": "20", "last_updated": after.isoformat(),
                   "attributes": {"unit_of_measurement": "kWh"}}
        price = {"state": "1", "last_updated": after.isoformat(),
                 "attributes": {"unit_of_measurement": "DKK/kWh"}}
        server.ECON_CACHE.update({"at": 0, "value": None})
        with patch.object(server, "history_rows", side_effect=lambda _, entity, __: rows if entity == "import" else []), \
             patch.object(server, "price_breakdown", return_value={"buyTotal": 1, "sellPrice": 0}):
            result = server.daily_economy({}, {}, counter, "import", None, None,
                                          price, "price", {})
        self.assertEqual(result["buyCostToday"], 5.0)


if __name__ == "__main__":
    unittest.main()

