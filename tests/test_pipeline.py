"""Тестирование основного конвейера расписания."""

import json

from schedule_manager.logger import setup_logger
from schedule_manager.pipeline.processor import process_schedule
from schedule_manager.factories.filters import create_category_filter


def save_events(tmp_path, events):
    file_path = tmp_path / "schedule.json"

    with file_path.open("w", encoding="utf-8") as file:
        json.dump(events, file, ensure_ascii=False)

    return file_path


def make_event(title, event_date, event_time, duration, category):
    return {
        "title": title,
        "date": event_date,
        "time": event_time,
        "duration": duration,
        "category": category,
    }


def test_process_schedule_sorts_events_and_finds_overlaps(tmp_path):
    events = [
        make_event("Встреча", "2026-03-21", "09:00", 60, "работа"),
        make_event("Вечер", "2026-03-20", "18:00", 60, "личное"),
        make_event("Утро", "2026-03-20", "09:00", 90, "работа"),
        make_event("Вторая встреча", "2026-03-20", "10:00", 60, "работа"),
    ]

    file_path = save_events(tmp_path, events)

    result, overlaps = process_schedule(file_path)

    assert [event["title"] for event in result] == [
        "Утро",
        "Вторая встреча",
        "Вечер",
        "Встреча",
    ]
    assert len(overlaps) == 1
    assert overlaps[0][0]["title"] == "Утро"
    assert overlaps[0][1]["title"] == "Вторая встреча"


def test_process_schedule_applies_filters(tmp_path):
    events = [
        make_event("Рабочая встреча", "2026-03-20", "09:00", 60, "работа"),
        make_event("Прогулка", "2026-03-20", "12:00", 60, "личное"),
    ]

    file_path = save_events(tmp_path, events)

    result, _ = process_schedule(
        file_path,
        [create_category_filter("работа")],
    )

    assert len(result) == 1
    assert result[0]["title"] == "Рабочая встреча"


def test_process_schedule_writes_logs(tmp_path):
    events = [
        make_event(
            "Рабочая встреча",
            "2026-03-20",
            "09:00",
            60,
            "работа",
        ),
    ]

    file_path = save_events(tmp_path, events)
    log_file = tmp_path / "app.log"

    logger = setup_logger(
        verbose=True,
        log_file=log_file,
    )

    process_schedule(file_path, logger=logger)

    for handler in logger.handlers:
        handler.flush()

    content = log_file.read_text(encoding="utf-8")

    assert "Загружено событий: 1" in content
    assert "После фильтрации осталось событий: 1" in content
    assert "Найдено пересечений: 0" in content