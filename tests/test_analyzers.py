
"""Тестирование функций анализа расписания."""

import pytest

from schedule_manager.analyzers.analysis import (
    find_overlapping_events,
    group_events_by_day,
    total_time_by_category,
)


def make_event(title, event_date, event_time, duration, category="работа"):
    return {
        "title": title,
        "date": event_date,
        "time": event_time,
        "duration": duration,
        "category": category,
    }


@pytest.mark.parametrize(
    ("events", "expected_count"),
    [
        (
            [
                make_event("Первое событие", "2026-03-20", "09:00", 60),
                make_event("Второе событие", "2026-03-20", "09:30", 60),
            ],
            1,
        ),
        (
            [
                make_event("Первое событие", "2026-03-20", "09:00", 60),
                make_event("Второе событие", "2026-03-20", "10:00", 60),
            ],
            0,
        ),
        (
            [
                make_event("Первое событие", "2026-03-20", "09:00", 120),
                make_event("Второе событие", "2026-03-21", "09:30", 60),
            ],
            0,
        ),
        (
            [
                make_event("Ночное событие", "2026-03-20", "23:30", 90),
                make_event("Раннее событие", "2026-03-21", "00:15", 30),
            ],
            1,
        ),
    ],
)
def test_find_overlapping_events(events, expected_count):
    result = find_overlapping_events(events)

    assert len(result) == expected_count


def test_find_overlapping_events_returns_correct_pair():
    events = [
        make_event("Первое событие", "2026-03-20", "09:00", 60),
        make_event("Второе событие", "2026-03-20", "09:30", 60),
    ]

    result = find_overlapping_events(events)

    assert result[0][0]["title"] == "Первое событие"
    assert result[0][1]["title"] == "Второе событие"


def test_group_events_by_day():
    events = [
        make_event("Работа", "2026-03-20", "09:00", 60),
        make_event("Встреча", "2026-03-20", "12:00", 60),
        make_event("Прогулка", "2026-03-21", "17:00", 90),
    ]

    result = group_events_by_day(events)

    assert len(result) == 2
    assert len(result["2026-03-20"]) == 2
    assert len(result["2026-03-21"]) == 1


def test_group_events_by_day_empty_list():
    assert group_events_by_day([]) == {}


def test_group_events_by_day_returns_copies():
    events = [
        make_event("Работа", "2026-03-20", "09:00", 60),
    ]

    result = group_events_by_day(events)
    result["2026-03-20"][0]["title"] = "Изменённое название"

    assert events[0]["title"] == "Работа"


@pytest.mark.parametrize(
    ("events", "expected"),
    [
        (
            [
                make_event("Работа", "2026-03-20", "09:00", 540),
                make_event("Встреча", "2026-03-20", "18:00", 60),
                make_event("Прогулка", "2026-03-21", "17:00", 90, "личное"),
            ],
            {"работа": 600, "личное": 90},
        ),
        ([], {}),
        (
            [make_event("Учёба", "2026-03-20", "10:00", 120)],
            {"работа": 120},
        ),
    ],
)
def test_total_time_by_category(events, expected):
    assert total_time_by_category(events) == expected
