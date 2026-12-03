import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import unusual_activity_detection as m
class AnomalyTests(unittest.TestCase):
    def test_the_outlier_is_the_only_flag(self):
        found = m.flags([
            {"name": "mon", "value": 10},
            {"name": "tue", "value": 10},
            {"name": "wed", "value": 10},
            {"name": "thu", "value": 100},
        ])
        self.assertEqual([row["name"] for row in found], ["thu"])
        self.assertGreaterEqual(found[0]["score"], 2)

    def test_a_flat_series_is_quiet(self):
        self.assertEqual(m.flags([{"name": "a", "value": 5}, {"name": "b", "value": 5}, {"name": "c", "value": 5}]), [])

    def test_two_points_are_rejected(self):
        with self.assertRaises(ValueError):
            m.flags([{"name": "a", "value": 1}, {"name": "b", "value": 9}])
