import unittest
from src.models import Aircraft


class TestAircraft(unittest.TestCase):
    def test_successful_creation_w_good_data(self):
        plane = Aircraft(
            call_sign="AFL123",
            origin_country="Russia",
            velocity=240.5,
            bar_altitude=10200.0,
        )

        self.assertEqual(plane.call_sign, "AFL123")
        self.assertEqual(plane.origin_country, "Russia")
        self.assertEqual(plane.velocity, 240.5)
        self.assertEqual(plane.bar_altitude, 10200.0)

    def test_validation_of_bad_data(self):
        plane = Aircraft(
            call_sign="  DLH456   ",
            origin_country=None,
            velocity=-100.5,
            bar_altitude="10200.0",
        )

        self.assertEqual(plane.call_sign, "DLH456")
        self.assertEqual(plane.origin_country, "UNKNOWN")
        self.assertEqual(plane.velocity, 0.0)
        self.assertEqual(plane.bar_altitude, 10200.0)

    def test_validation_of_completely_bad_data(self):
        plane = Aircraft(
            call_sign="", origin_country="  ", velocity="letters", bar_altitude=None
        )

        self.assertEqual(plane.call_sign, "UNKNOWN")
        self.assertEqual(plane.origin_country, "UNKNOWN")
        self.assertEqual(plane.velocity, 0.0)
        self.assertEqual(plane.bar_altitude, 0.0)

    def test_aircraft_comparison_by_altitude(self):
        low_plane = Aircraft("LOW11", "China", 320.0, 12000.0)
        high_plane = Aircraft("HIGH11", "South_Korea", 300.0, 15000.0)

        self.assertTrue(low_plane < high_plane)
        self.assertFalse(high_plane < low_plane)

    def test_aircraft_equality(self):
        plane_a = Aircraft("A", "China", 300.0, 12000.0)
        plane_b = Aircraft("B", "South_Korea", 300.0, 15000.0)
        plane_c = Aircraft("C", "Japan", 300.0, 12000.0)

        self.assertTrue(plane_a == plane_c)
        self.assertFalse(plane_a == plane_b)

    def test_dict(self):
        original_plane = Aircraft("SMPL123", "South_Korea", 300.0, 15000.0)

        plane_dict = original_plane.to_dict()
        expected_dict = {
            "call_sign": "SMPL123",
            "origin_country": "South_Korea",
            "velocity": 300.0,
            "bar_altitude": 15000.0,
        }

        self.assertEqual(plane_dict, expected_dict)

        restored_plane = Aircraft.from_dict(plane_dict)
        self.assertEqual(restored_plane.call_sign, "SMPL123")
        self.assertEqual(restored_plane.origin_country, "South_Korea")

    def test_invalid_type_comparison(self) -> None:
        plane = Aircraft("TEST", "Russia", 200.0, 5000.0)
        self.assertNotEqual(plane, "not_an_aircraft_object")
        self.assertIn("Callsign:'TEST'", repr(plane))
