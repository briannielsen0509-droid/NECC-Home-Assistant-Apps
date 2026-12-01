"""Phase readings must never be invented from active power."""
import sys
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "app"))
import server


def entity(name, value, unit="W"):
    return {"entity_id": name, "state": str(value),
            "last_updated": "2026-12-01T04:00:00+00:00",
            "attributes": {"unit_of_measurement": unit}}


class PhaseMeasurementTests(unittest.TestCase):
    def read(self, with_current=False):
        config = {"entities": {
            "power": ["sensor.p1_meter_effekt"],
            "l1_power": ["sensor.l1"], "l2_power": ["sensor.l2"],
            "l3_power": ["sensor.l3"],
            "l1_current": ["sensor.a1"], "l1_voltage": ["sensor.v1"]}}
        states = [entity("sensor.p1_meter_effekt", 3200),
                  entity("sensor.l1", 1000), entity("sensor.l2", 1100),
                  entity("sensor.l3", 1100)]
        if with_current:
            states += [entity("sensor.a1", 5.3, "A"),
                       entity("sensor.v1", 222.8, "V")]
        with patch.object(server, "load_config", return_value=config), \
             patch.object(server, "ha_states", return_value=states), \
             patch.object(server, "optimizer_price_config", return_value=({}, "test")):
            return server.live_payload()

    def test_missing_current_and_voltage_are_unknown(self):
        phases = self.read()["phases"]
        self.assertEqual([p["powerW"] for p in phases], [1000, 1100, 1100])
        self.assertEqual([p["currentA"] for p in phases], [None, None, None])
        self.assertEqual([p["voltageV"] for p in phases], [None, None, None])

    def test_measured_current_and_voltage_are_preserved(self):
        phases = self.read(with_current=True)["phases"]
        self.assertEqual(phases[0]["currentA"], 5.3)
        self.assertEqual(phases[0]["voltageV"], 222.8)
        self.assertIsNone(phases[1]["currentA"])


if __name__ == "__main__":
    unittest.main()
