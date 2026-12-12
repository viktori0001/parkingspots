# === Stage 18: Серии по дням ===
# Project: ParkingSpots
from datetime import date, timedelta
from collections import deque


def calculate_consecutive_days(records):
    """Расчёт серий подряд идущих дней с действиями над «место».

    records: список кортежей (date, место) — история действий.
    Возвращает список серий, где каждая серия — список дней подряд,
    за которыми произошло хотя бы одно действие.
    """
    if not records:
        return []

    sorted_records = sorted(records, key=lambda r: r[0])

    consecutive_days = []
    current_series = [sorted_records[0][0]]

    for record in sorted_records[1:]:
        record_date = record[0]
        expected_date = current_series[-1] + timedelta(days=1)

        if record_date == expected_date:
            current_series.append(record_date)
        else:
            consecutive_days.append(current_series)
            current_series = [record_date]

    consecutive_days.append(current_series)
    return consecutive_days


def extract_unique_days(records):
    """Извлечение уникальных дней из истории действий в отсортированном виде."""
    if not records:
        return []

    sorted_records = sorted(records, key=lambda r: r[0])
    unique_days = [sorted_records[0][0]]

    for record in sorted_records[1:]:
        if record[0] != unique_days[-1]:
            unique_days.append(record[0])

    return unique_days


def count_actions_per_day(records):
    """Подсчёт количества действий по каждому дню."""
    if not records:
        return {}

    actions_count = {}
    for record_date, _ in records:
        actions_count[record_date] = actions_count.get(record_date, 0) + 1

    return actions_count


def find_longest_series(records):
    """Нахождение самой длинной серии подряд идущих дней."""
    series = calculate_consecutive_days(records)
    return max(series, key=len) if series else []


def get_series_lengths(records):
    """Получение длин всех серий подряд идущих дней."""
    series = calculate_consecutive_days(records)
    return [len(series) for series in series]


def summarize_consecutive_days(records):
    """Сводка по сериям: общее число дней и число серий."""
    series = calculate_consecutive_days(records)
    total_days = sum(len(series) for series in series)
    series_count = len(series)

    return {
        "total_days": total_days,
        "series_count": series_count,
        "longest_series": find_longest_series(records),
    }
