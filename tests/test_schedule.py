
"""Тестирование класса Schedule."""

import json

import pytest

from schedule_manager import Schedule


@pytest.fixture
def sample_events():
    return [
        {
            "title": "Работа",
            "date": "2026-03-20",
            "time": "09:00",
            "duration": 540,
            "category": "работа",
        },
        {
            "title": "Встреча с руководителем",
            "date": "2026-03-20",
            "time": "12:00",
            "duration": 60,
            "category": "работа",
        },
    ]


def test_schedule_creation_and_empty_schedule(sample_events):
    schedule = Schedule(sample_events)
    empty_schedule = Schedule([])

    assert len(schedule) == 2
    assert len(empty_schedule) == 0


def test_schedule_string(sample_events):
    schedule = Schedule(sample_events)

    assert str(schedule) == "Расписание: 2 событий"


def test_schedule_iteration(sample_events):
    schedule = Schedule(sample_events)

    events = list(schedule)

    assert len(events) == 2
    assert events[0]["title"] == "Работа"


def test_schedule_call_without_filter(sample_events):
    schedule = Schedule(sample_events)

    assert len(schedule()) == 2


def test_schedule_call_with_filter(sample_events):
    schedule = Schedule(sample_events)

    result = schedule(
        lambda event: event["category"] == "работа"
    )

    assert len(result) == 2
    assert result[0]["title"] == "Работа"


def test_events_property_returns_copy(sample_events):
    schedule = Schedule(sample_events)

    events = schedule.events
    events.clear()

    assert len(schedule) == 2


def test_from_events_list(sample_events):
    schedule = Schedule.from_events_list(sample_events)

    assert len(schedule) == 2


def test_from_json(tmp_path, sample_events):
    file_path = tmp_path / "schedule.json"

    with file_path.open("w", encoding="utf-8") as file:
        json.dump(sample_events, file, ensure_ascii=False)

    schedule = Schedule.from_json(file_path)

    assert len(schedule) == 2


def test_from_json_missing_file(tmp_path):
    file_path = tmp_path / "missing.json"

    with pytest.raises(FileNotFoundError):
        Schedule.from_json(file_path)


@pytest.mark.parametrize(
    "invalid_event",
    [
        {"title": "Без остальных полей"},
        {
            "title": "Работа",
            "date": "неправильная дата",
            "time": "09:00",
            "duration": 60,
            "category": "работа",
        },
        {
            "title": "Работа",
            "date": "2026-03-20",
            "time": "09:00",
            "duration": -10,
            "category": "работа",
        },
    ],
)
def test_schedule_rejects_invalid_events(invalid_event):
    with pytest.raises(ValueError):
        Schedule([invalid_event])
