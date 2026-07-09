from src.api.api_services import OpenSkyAndNominatimAPI
from src.storage import JsonAircraftStorage
from src.cli import AircraftAppCLI


def main() -> None:
    api_client = OpenSkyAndNominatimAPI()
    storage = JsonAircraftStorage("aircrafts_database.json")

    app = AircraftAppCLI(api_service=api_client, storage=storage)

    app.run()


if __name__ == "__main__":
    main()
