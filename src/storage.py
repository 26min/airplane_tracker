import json
import os
from abc import ABC, abstractmethod
from typing import Any, Dict, List
from src.models import Aircraft


class BaseAircraftStorage(ABC):
    @abstractmethod
    def add_aircraft(self, aircraft: Aircraft) -> None:
        pass

    @abstractmethod
    def get_aircrafts(self, **criteria: Any) -> List[Aircraft]:
        pass

    @abstractmethod
    def delete_aircraft(self, call_sign: str) -> bool:
        pass


class JsonAircraftStorage(BaseAircraftStorage):
    def __init__(self, filename: str = "aircrafts.json"):
        self._filename = filename
        # Если файла еще нет, создаем пустой JSON-массив [], чтобы не было ошибок чтения
        if not os.path.exists(self._filename):
            self._write_file([])

    def _read_file(self) -> List[Dict[str, Any]]:
        try:
            with open(self._filename, "r", encoding="utf-8") as f:
                return json.load(f)
        except (json.JSONDecodeError, FileNotFoundError):
            return []

    def _write_file(self, data: List[Dict[str, Any]]) -> None:
        with open(self._filename, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=4)

    def add_aircraft(self, aircraft: Aircraft) -> None:
        data = self._read_file()
        data = [item for item in data if item.get("call_sign") != aircraft.call_sign]
        data.append(aircraft.to_dict())
        self._write_file(data)

    def get_aircrafts(self, **criteria: Any) -> List[Aircraft]:
        raw_data = self._read_file()
        aircrafts = [Aircraft.from_dict(item) for item in raw_data]

        for key, value in criteria.items():
            if value is not None:
                aircrafts = [a for a in aircrafts if getattr(a, key, None) == value]

        return aircrafts

    def delete_aircraft(self, call_sign: str) -> bool:
        data = self._read_file()
        initial_length = len(data)

        data = [item for item in data if item.get("call_sign") != call_sign]

        if len(data) < initial_length:
            self._write_file(data)
            return True
        return False
