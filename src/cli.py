from src.api.api_services import BaseAircraftAPI
from src.storage import BaseAircraftStorage
from src.models import Aircraft


class AircraftAppCLI:
    def __init__(
        self, api_service: BaseAircraftAPI, storage: BaseAircraftStorage
    ) -> None:
        self._api = api_service
        self._storage = storage

    def run(self) -> None:
        while True:
            print("\n" + "=" * 45)
            print("   МОНИТОРИНГ ВОЗДУШНОГО ПРОСТРАНСТВА")
            print("=" * 45)
            print("1. Запросить самолеты над страной и сохранить")
            print("2. Получить ТОП-N самолетов по высоте полета")
            print("3. Найти самолеты по стране их регистрации")
            print("4. Выйти из программы")
            print("-" * 45)

            choice = input("Выберите действие (1-4): ").strip()

            if choice == "1":
                self._handle_fetch_and_save()
            elif choice == "2":
                self._handle_top_by_altitude()
            elif choice == "3":
                self._handle_filter_by_origin()
            elif choice == "4":
                print("\nПрограмма успешно завершена. Счастливого пути!")
                break
            else:
                print("\nОшибка: Неверный ввод. Пожалуйста, выберите пункт от 1 до 4.")

    def _handle_fetch_and_save(self) -> None:
        country = input("\nВведите название страны на английском: ").strip()
        if not country:
            print("Ошибка: Название страны не может быть пустым.")
            return

        print(f"Шаг 1: Запрос географических границ для '{country}'.")
        try:
            bbox = self._api.get_country_coordinates(country)
            print(
                "Границы успешно получены. "
                "Шаг 2: Сканирование воздушного пространства."
            )

            raw_states = self._api.get_aircrafts_in_airspace(bbox)

            if not raw_states:
                print(
                    f"В небе над страной '{country}' сейчас нет активных самолетов (или превышен лимит API)."
                )
                return

            saved_count = 0
            for state in raw_states:
                if not isinstance(state, list) or len(state) < 10:
                    continue

                call_sign_val = state[1]
                origin_country_val = state[2]
                velocity_val = state[9]
                bar_altitude_val = state[7]

                aircraft = Aircraft(
                    call_sign=call_sign_val,
                    origin_country=origin_country_val,
                    velocity=velocity_val,
                    bar_altitude=bar_altitude_val,
                )
                self._storage.add_aircraft(aircraft)
                saved_count += 1

            print(f"Успех! В локальную базу JSON сохранено самолетов: {saved_count}")

        except Exception as e:
            print(f"Произошла ошибка при обработке запроса: {e}")

    def _handle_top_by_altitude(self) -> None:
        try:
            n = int(input("\nВведите число N для вывода ТОП самолетов по высоте: "))
            if n <= 0:
                print("Ошибка: Число N должно быть больше нуля.")
                return
        except ValueError:
            print("Ошибка: Пожалуйста, введите корректное целое число.")
            return

        aircrafts = self._storage.get_aircrafts()
        if not aircrafts:
            print(
                "В локальной базе JSON еще нет данных. Сначала выполните запрос (Пункт 1)."
            )
            return

        sorted_aircrafts = sorted(aircrafts, reverse=True)
        top_n = sorted_aircrafts[:n]

        print(f"\n--- ТОП-{len(top_n)} САМЫХ ВЫСОКОЛЕТЯЩИХ САМОЛЕТОВ ---")
        for i, a in enumerate(top_n, 1):
            print(
                f"{i}. Позывной: {a.call_sign:8} |"
                f" Высота: {a.bar_altitude:7.1f} м |"
                f" Скорость: {a.velocity:5.1f} м/с |"
                f" Регистрация: {a.origin_country}"
            )

    def _handle_filter_by_origin(self) -> None:
        origin = input("\nВведите страну регистрации для поиска в базе: ").strip()
        if not origin:
            print("Ошибка: Страна поиска не может быть пустой.")
            return

        aircrafts = self._storage.get_aircrafts(origin_country=origin)

        if not aircrafts:
            print(
                f"В сохраненном JSON-файле не найдено самолетов с регистрацией в '{origin}'."
            )
            return

        print(
            f"\n--- НАЙДЕННЫЕ САМОЛЕТЫ С РЕГИСТРАЦИЕЙ В '{origin.upper()}' ({len(aircrafts)} шт.) ---"
        )
        for i, a in enumerate(aircrafts, 1):
            print(
                f"{i}. Позывной: {a.call_sign:8} | Высота: {a.bar_altitude:7.1f} м | Скорость: {a.velocity:5.1f} м/с"
            )
