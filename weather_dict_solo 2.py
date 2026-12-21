"""Практична робота №3 (Варіант 7) — самостійний варіант без команди."""

from __future__ import annotations

from typing import Dict, List, Tuple

WEATHER_DATA: Dict[int, Tuple[float, float]] = {
    1: (4.2, -2.5),
    2: (3.0, 1.4),
    3: (0.0, 3.2),
    4: (5.5, 4.8),
    5: (2.1, -0.8),
    6: (6.0, 2.0),
    7: (1.8, -4.0),
}


def print_all_values(data: Dict[int, Tuple[float, float]]) -> None:
    """Виводить усі значення словника."""
    if not data:
        print("Словник порожній.")
        return
    print("Усі значення словника (опади мм, температура °C):")
    for day, values in data.items():
        print(f"  День {day}: {values}")


def add_or_update_record(data: Dict[int, Tuple[float, float]], day: int, precip_mm: float, temp_c: float) -> None:
    """Додає або оновлює запис у словнику з перевіркою коректності."""
    if isinstance(day, bool) or not isinstance(day, int) or not (1 <= day <= 31):
        raise ValueError("Номер дня має бути цілим числом від 1 до 31.")
    if precip_mm < 0:
        raise ValueError("Кількість опадів не може бути від'ємною.")
    data[day] = (float(precip_mm), float(temp_c))


def delete_record(data: Dict[int, Tuple[float, float]], day: int) -> None:
    """Видаляє запис за ключем; при відсутності викликає KeyError."""
    if day not in data:
        raise KeyError(f"Запис за день {day} відсутній у словнику.")
    del data[day]


def print_sorted_by_keys(data: Dict[int, Tuple[float, float]]) -> None:
    """Перегляд словника за відсортованими ключами."""
    sorted_keys = sorted(data.keys())
    print("Вміст словника за відсортованими ключами:")
    for day in sorted_keys:
        precip, temp = data[day]
        print(f"  День {day}: опади = {precip:.1f} мм, температура = {temp:+.1f} °C")


def calc_precipitation_by_type(data: Dict[int, Tuple[float, float]]) -> Tuple[float, float]:
    """Варіант 7: підрахунок опадів у вигляді снігу (T <= 0 °C) та дощу (T > 0 °C)."""
    snow_mm = 0.0
    rain_mm = 0.0
    for precip, temp in data.values():
        if temp > 0:
            rain_mm += precip
        else:
            snow_mm += precip
    return snow_mm, rain_mm


def calc_stats(data: Dict[int, Tuple[float, float]]) -> Dict[str, float]:
    """Додаткова аналітика: середні та екстремальні значення."""
    if not data:
        return {}
    precips = [v[0] for v in data.values()]
    temps = [v[1] for v in data.values()]
    return {
        "days_count": float(len(data)),
        "avg_precip": sum(precips) / len(precips),
        "max_precip": max(precips),
        "avg_temp": sum(temps) / len(temps),
        "min_temp": min(temps),
        "max_temp": max(temps),
    }


def filter_days_by_temp(data: Dict[int, Tuple[float, float]], min_temp: float, max_temp: float) -> List[int]:
    """Повертає відсортований список днів, температура яких у заданому діапазоні."""
    if min_temp > max_temp:
        raise ValueError("Мінімальна температура не може перевищувати максимальну.")
    return sorted(day for day, (_, temp) in data.items() if min_temp <= temp <= max_temp)


def run_demo() -> None:
    data = dict(WEATHER_DATA)
    print_all_values(data)
    print_sorted_by_keys(data)
    snow, rain = calc_precipitation_by_type(data)
    print(f"Сніг (T <= 0°C): {snow:.1f} мм | Дощ (T > 0°C): {rain:.1f} мм")
    stats = calc_stats(data)
    print(
        f"Статистика: сер. опади={stats['avg_precip']:.2f} мм, "
        f"сер. T={stats['avg_temp']:+.2f} °C, min T={stats['min_temp']:+.1f} °C, max T={stats['max_temp']:+.1f} °C"
    )
    print("Дні з температурою від 0 до +5 °C:", filter_days_by_temp(data, 0.0, 5.0))
    try:
        delete_record(data, 99)
    except KeyError as exc:
        print("Перехоплено виняток:", exc)


if __name__ == "__main__":
    run_demo()
