from abc import ABC, abstractmethod
from typing import Any, Dict, List
import requests


class BaseAircraftAPI(ABC):

    @abstractmethod
    def get_country_coordinates(self, country_name: str) -> Dict[str, float]:
        pass

    @abstractmethod
    def get_aircrafts_in_airspace(self, bbox: Dict[str, float]) -> List[List[Any]]:
        pass


class OpenSkyAndNominatimAPI(BaseAircraftAPI):
    def __init__(self) -> None:
        self._headers = {
            "User-Agent": (
                "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                "AppleWebKit/537.36 (KHTML, like Gecko) "
                "Chrome/120.0.0.0 Safari/537.36"
            ),
            "Accept": "application/json",
            "Accept-Language": "ru-RU,ru;q=0.9,en-US;q=0.8,en;q=0.7",
        }

        self._nominatim_url = "https://nominatim.openstreetmap.org/search"
        self._opensky_url = "https://opensky-network.org/api/states/all"

    def get_country_coordinates(self, country_name: str) -> Dict[str, float]:
        query_name = (
            "Metropolitan France" if country_name.lower() == "france" else country_name
        )
        params: Dict[str, str] = {"country": query_name, "format": "json"}
        try:
            response = requests.get(
                self._nominatim_url,
                params=params,
                headers=self._headers,
                timeout=10,
                proxies={"http": "", "https": ""},
            )
            response.raise_for_status()
            data = response.json()

            if not data:
                raise ValueError(f"Страна '{country_name}' не найдена в Nominatim API.")
            first_match = data[0]
            bbox_raw = first_match["boundingbox"]

            return {
                "lamin": float(bbox_raw[0]),
                "lamax": float(bbox_raw[1]),
                "lomin": float(bbox_raw[2]),
                "lomax": float(bbox_raw[3]),
            }
        except requests.RequestException as e:
            raise RuntimeWarning(f"Ошибка сети при запросе к Nominatim API: {e}")

    def get_aircrafts_in_airspace(self, bbox: Dict[str, float]) -> List[List[Any]]:
        if not bbox:
            return []

        params: Dict[str, float] = {
            "lamin": bbox["lamin"],
            "lamax": bbox["lamax"],
            "lomin": bbox["lomin"],
            "lomax": bbox["lomax"],
        }

        try:
            response = requests.get(
                self._opensky_url,
                params=params,
                headers=self._headers,
                timeout=15,
                proxies={"http": "", "https": ""},
            )
            if response.status_code == 404:
                return []

            response.raise_for_status()
            res_json = response.json()

            states = res_json.get("states")
            return states if states is not None else []
        except requests.RequestException as e:
            raise RuntimeWarning(f"Ошибка сети при запросе к OpenSky API: {e}")


# if __name__ == "__main__":
#     print("=== ТЕСТИРОВАНИЕ СЕТЕВОГО МОДУЛЯ ===")
#     api = OpenSkyAndNominatimAPI()
#
#     test_country = "Montenegro"
#     print(f"\n1. Отправляем запрос в Nominatim для страны: {test_country}...")
#
#     try:
#         coordinates = api.get_country_coordinates(test_country)
#         print(" Успех! Границы страны получены:", coordinates)
#
#         print(f"\n2. Отправляем координаты в OpenSky Network...")
#         raw_aircrafts = api.get_aircrafts_in_airspace(coordinates)
#         print(
#             f" Результат: Успешно обработано. Найдено самолетов: {len(raw_aircrafts)}"
#         )
#
#     except Exception as e:
#         print(f"\n Произошла ошибка во время проверки: {e}")
