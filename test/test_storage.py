import os
import unittest

from src.models import Aircraft
from src.storage import JsonAircraftStorage


class TestJsonAircraftStorage(unittest.TestCase):
    def setUp(self) -> None:
        self.test_filename = "test_aircrafts_db.json"
        self.storage = JsonAircraftStorage(self.test_filename)

    def tearDown(self) -> None:
        if os.path.exists(self.test_filename):
            os.remove(self.test_filename)

    def test_add_and_get_aircraft(self) -> None:
        plane = Aircraft("AFL100", "Russia", 250.0, 10000.0)
        self.storage.add_aircraft(plane)

        loaded_planes = self.storage.get_aircrafts()

        self.assertEqual(len(loaded_planes), 1)
        self.assertEqual(loaded_planes[0].call_sign, "AFL100")
        self.assertEqual(loaded_planes[0].origin_country, "Russia")

    def test_dynamic_filtering_by_country(self) -> None:
        plane1 = Aircraft("CH1", "China", 300.0, 12000.0)
        plane2 = Aircraft("CH2", "China", 280.0, 11000.0)
        plane3 = Aircraft("US1", "USA", 310.0, 13000.0)

        self.storage.add_aircraft(plane1)
        self.storage.add_aircraft(plane2)
        self.storage.add_aircraft(plane3)

        china_planes = self.storage.get_aircrafts(origin_country="China")

        self.assertEqual(len(china_planes), 2)
        for p in china_planes:
            self.assertEqual(p.origin_country, "China")

    def test_delete_aircraft(self) -> None:
        plane = Aircraft("DEL123", "Russia", 200.0, 5000.0)
        self.storage.add_aircraft(plane)

        self.assertTrue(self.storage.delete_aircraft("DEL123"))
        self.assertEqual(len(self.storage.get_aircrafts()), 0)

        self.assertFalse(self.storage.delete_aircraft("DEL123"))

    def test_corrupted_json_handling(self) -> None:
        with open(self.test_filename, "w", encoding="utf-8") as f:
            f.write("not valid json text")

        loaded = self.storage.get_aircrafts()
        self.assertEqual(loaded, [])
