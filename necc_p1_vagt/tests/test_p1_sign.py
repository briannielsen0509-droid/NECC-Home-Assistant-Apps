"""P1 sign is authoritative; a frozen Node-RED direction never flips it."""
import sys
import unittest
from datetime import datetime
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "app"))
import server


def entity(name, value, updated="2026-12-02T08:00:00+00:00"):
    return {"entity_id": name, "state": str(value), "last_updated": updated,
            "attributes": {"unit_of_measurement": "W"}}


class SignedP1Tests(unittest.TestCase):
    def payload(self, power, legacy):
        config = {"entities": {
            "power": ["sensor.p1_meter_effekt"],
            "direction": ["sensor.niller_energy_engine_niller_energy_p1_status"],
            "l1_power": ["sensor.l1"], "l2_power": ["sensor.l2"],
            "l3_power": ["sensor.l3"]}}
        states = [entity("sensor.p1_meter_effekt", power),
                  entity("sensor.niller_energy_engine_niller_energy_p1_status", legacy,
                         "2026-11-23T13:42:56+00:00"),
                  entity("sensor.l1", power), entity("sensor.l2", 0), entity("sensor.l3", 0)]
        with patch.object(server, "load_config", return_value=config), \
             patch.object(server, "ha_states", return_value=states), \
             patch.object(server, "optimizer_price_config", return_value=({}, "test")):
            return server.live_payload()

    def test_export_is_not_flipped_by_stale_import(self):
        value = self.payload(-260, "IMPORT")
        self.assertEqual(value["powerW"], -260)
        self.assertEqual(value["direction"], "EXPORT")
        self.assertEqual(value["legacyDirection"], "IMPORT")

    def test_import_is_not_flipped_by_stale_export(self):
        value = self.payload(320, "EXPORT")
        self.assertEqual(value["powerW"], 320)
        self.assertEqual(value["direction"], "IMPORT")

    def test_zero_has_no_claimed_direction(self):
        self.assertIsNone(self.payload(0, "IMPORT")["direction"])

    def test_unchanged_counter_has_zero_daily_energy(self):
        server.DAILY_BASELINES.clear()
        before = datetime.now(server.LOCAL_TZ).replace(hour=0, minute=0, second=0, microsecond=0)
        # HA history returns a synthetic state just before local midnight.
        from datetime import timedelta
        row = {"state": "8447.952", "last_updated": (before - timedelta(minutes=1)).isoformat()}
        with patch.object(server, "history_rows", return_value=[row]):
            today = server.energy_today({}, {"state": "8447.952",
                "attributes": {"unit_of_measurement": "kWh"}}, "sensor.export")
        self.assertEqual(today, 0.0)

    def test_changed_counter_without_midnight_sample_is_unknown(self):
        server.DAILY_BASELINES.clear()
        from datetime import timedelta
        midnight = datetime.now(server.LOCAL_TZ).replace(hour=0, minute=0, second=0, microsecond=0)
        row = {"state": "10", "last_updated": (midnight - timedelta(minutes=1)).isoformat()}
        with patch.object(server, "history_rows", return_value=[row]):
            self.assertIsNone(server.energy_today({}, {"state": "11",
                "attributes": {"unit_of_measurement": "kWh"}}, "sensor.export"))


if __name__ == "__main__":
    unittest.main()
