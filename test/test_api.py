import unittest
from unittest.mock import MagicMock, patch

import requests

from src.api.api_services import OpenSkyAndNominatimAPI


class TestAircraftAPIWithMock(unittest.TestCase):
    @patch("requests.get")
    def test_get_coutry_coordinates_success(self, mock_get: MagicMock) -> None:
        mock_response = MagicMock()
        mock_response.json.return_value = [
            {"boundingbox": ["45.81", "47.80", "5.95", "10.49"]}
        ]
        mock_get.return_value = mock_response

        api = OpenSkyAndNominatimAPI()
        coordinates = api.get_country_coordinates("Switzerland")

        self.assertEqual(coordinates["lamin"], 45.81)
        self.assertEqual(coordinates["lamax"], 47.80)
        self.assertEqual(coordinates["lomin"], 5.95)
        self.assertEqual(coordinates["lomax"], 10.49)

    @patch("requests.get")
    def test_get_aircragts_in_airspace_404_empty(self, mock_get: MagicMock) -> None:
        mock_response = MagicMock()
        mock_response.status_code = 404
        mock_get.return_value = mock_response

        api = OpenSkyAndNominatimAPI()
        bbox = {"lamin": 45.0, "lamax": 47.0, "lomin": 5.0, "lomax": 10.0}

        planes = api.get_aircrafts_in_airspace(bbox)

        self.assertEqual(planes, [])

    @patch("requests.get")
    def test_get_country_coordinates_network_error(self, mock_get: MagicMock) -> None:
        mock_get.side_effect = requests.RequestException("No internet connectio")
        api = OpenSkyAndNominatimAPI()
        with self.assertRaises(RuntimeWarning):
            api.get_country_coordinates("Switzerland")
