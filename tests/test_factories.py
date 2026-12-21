
"""Тестирование фабричных функций."""

import pytest

from schedule_manager.models.schedule import Schedule
from schedule_manager.factories.filters import (
    create_date_filter,
    create_category_filter,
    create_title_filter,
    create_pipeline,
)


@pytest.mark.parametrize(
    ("event_date", "expected"),
    [
        ("2026-03-21", True),
        ("2026-03-20", False),
        ("2026-03-19", False),
    ],
)
def test_date_filter(event_date, expected):
    date_filter = create_date_filter("2026-03-20")

    assert date_filter({"date": event_date}) is expected


def test_date_filter_keeps_its_own_date():
    first_filter = create_date_filter("2026-03-20")
    second_filter = create_date_filter("2026-03-22")

    event = {"date": "2026-03-21"}

    assert first_filter(event) is True
    assert second_filter(event) is False


def test_date_filter_rejects_invalid_date():
    with pytest.raises(ValueError):
        create_date_filter("не дата")


@pytest.mark.parametrize(
    ("category", "event_category", "expected"),
    [
        ("работа", "работа", True),
        ("работа", "личное", False),
        ("РАБОТА", "работа", True),
        (" работа ", "работа ", True),
    ],
)
def test_category_filter(category, event_category, expected):
    category_filter = create_category_filter(category)

    assert category_filter({"category": event_category}) is expected


def test_category_filter_rejects_empty_category():
    with pytest.raises(ValueError):
        create_category_filter("   ")


@pytest.mark.parametrize(
    ("keyword", "title", "expected"),
    [
        ("встреча", "Встреча с руководителем", True),
        ("встреча", "Подготовка проекта", False),
        ("РАБОТА", "Работа над проектом", True),
        ("проект", "Работа над проектом", True),
    ],
)
def test_title_filter(keyword, title, expected):
    title_filter = create_title_filter(keyword)

    assert title_filter({"title": title}) is expected


def test_title_filter_rejects_empty_keyword():
    with pytest.raises(ValueError):
        create_title_filter("   ")


def test_pipeline_combines_filters():
    pipeline = create_pipeline([
        create_category_filter("работа"),
        create_title_filter("встреча"),
    ])

    assert pipeline({
        "category": "работа",
        "title": "Встреча с руководителем",
    }) is True

    assert pipeline({
        "category": "личное",
        "title": "Встреча с друзьями",
    }) is False


def test_empty_pipeline_accepts_any_event():
    pipeline = create_pipeline([])

    assert pipeline({"category": "личное", "title": "Прогулка"}) is True


def test_pipeline_filters_schedule_events():
    events = [
        {
            "title": "Встреча с руководителем",
            "date": "2026-03-20",
            "time": "12:00",
            "duration": 60,
            "category": "работа",
        },
        {
            "title": "Прогулка",
            "date": "2026-03-21",
            "time": "17:00",
            "duration": 90,
            "category": "личное",
        },
        {
            "title": "Рабочая встреча",
            "date": "2026-03-22",
            "time": "10:00",
            "duration": 45,
            "category": "работа",
        },
    ]

    schedule = Schedule.from_events_list(events)

    pipeline = create_pipeline([
        create_category_filter("работа"),
        create_title_filter("встреча"),
    ])

    result = schedule(pipeline)

    assert len(result) == 2
    assert result[0]["title"] == "Встреча с руководителем"
    assert result[1]["title"] == "Рабочая встреча"
