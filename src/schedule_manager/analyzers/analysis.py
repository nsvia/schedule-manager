
"""Классы и функции для анализа расписания."""

from datetime import date, datetime, time, timedelta


def find_overlapping_events(events: list[dict]) -> list[tuple[dict, dict]]:
    """Находит пары событий, время проведения которых пересекается."""
    event_intervals = []

    for event in events:
        event_date = date.fromisoformat(event["date"])
        event_time = time.fromisoformat(event["time"])

        start = datetime.combine(event_date, event_time)
        end = start + timedelta(minutes=event["duration"])

        event_intervals.append((start, end, event))

    overlaps = []

    for index, (start_a, end_a, event_a) in enumerate(event_intervals):
        for start_b, end_b, event_b in event_intervals[index + 1:]:
            if start_a < end_b and start_b < end_a:
                overlaps.append((event_a.copy(), event_b.copy()))

    return overlaps


def group_events_by_day(events: list[dict]) -> dict[str, list[dict]]:
    """Группирует события по датам."""
    grouped_events = {}

    for event in events:
        event_date = event["date"]

        if event_date not in grouped_events:
            grouped_events[event_date] = []

        grouped_events[event_date].append(event.copy())

    return grouped_events


def total_time_by_category(events: list[dict]) -> dict[str, int]:
    """Подсчитывает общее время событий для каждой категории."""
    category_totals = {}

    for event in events:
        category = event["category"]
        duration = event["duration"]

        if category not in category_totals:
            category_totals[category] = 0

        category_totals[category] += duration

    return category_totals


class ScheduleAnalyzer:
    """Класс для анализа событий расписания."""

    @classmethod
    def find_overlapping_events(cls, events: list[dict]) -> list[tuple[dict, dict]]:
        """Находит пересекающиеся события."""
        return find_overlapping_events(events)

    @classmethod
    def group_events_by_day(cls, events: list[dict]) -> dict[str, list[dict]]:
        """Группирует события по датам."""
        return group_events_by_day(events)

    @classmethod
    def total_time_by_category(cls, events: list[dict]) -> dict[str, int]:
        """Подсчитывает время событий по категориям."""
        return total_time_by_category(events)
