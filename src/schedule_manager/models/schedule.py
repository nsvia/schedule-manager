"""Модуль для хранения и управления расписанием событий."""

import json
from datetime import date, time
from pathlib import Path
from typing import Callable


class Schedule:
    """Класс для хранения и обработки расписания событий."""

    def __init__(self, events: list[dict]) -> None:
        """Создаёт расписание и проверяет переданные события."""
        self._events = []

        for event in events:
            self._validate_event(event)
            self._events.append(event.copy())

    @staticmethod
    def _validate_event(event: dict) -> None:
        """Проверяет корректность структуры и значений события."""
        required_fields = {
            "title", "date", "time", "duration", "category"
        }

        if not isinstance(event, dict):
            raise ValueError("Событие должно быть словарём.")

        if not required_fields.issubset(event):
            raise ValueError("В событии отсутствуют обязательные поля.")

        if not isinstance(event["title"], str) or not event["title"].strip():
            raise ValueError("Название события не может быть пустым.")

        if not isinstance(event["category"], str) or not event["category"].strip():
            raise ValueError("Категория не может быть пустой.")

        if not isinstance(event["date"], str):
            raise ValueError("Дата должна быть строкой.")

        try:
            date.fromisoformat(event["date"])
            time.fromisoformat(event["time"])
        except ValueError as e:
            raise ValueError("Некорректный формат даты или времени.") from e

        if (
            not isinstance(event["duration"], int)
            or isinstance(event["duration"], bool)
            or event["duration"] <= 0
        ):
            raise ValueError("Продолжительность должна быть целым числом.")


    @classmethod
    def from_json(cls, path: str | Path) -> "Schedule":
        """Создаёт расписание из JSON-файла."""
        file_path = Path(path)

        with file_path.open("r", encoding="utf-8") as file:
            events = json.load(file)

        if not isinstance(events, list):
            raise ValueError("JSON-файл должен содержать список событий.")

        return cls(events)

    @classmethod
    def from_events_list(cls, events: list[dict]) -> "Schedule":
        """Создает расписание из списка событий."""
        return cls(events)

    def __len__(self) -> int:
        """Возвращает количество событий."""
        return len(self._events)

    def __str__(self) -> str:
        """Возвращает текстовое описание расписания."""
        return f"Расписание: {len(self)} событий"

    def __iter__(self):
        """Позволяет перебирать события расписания."""
        return iter([event.copy() for event in self._events])

    def __call__(
            self,
            predicate: Callable[[dict], bool] | None = None
    ) -> list[dict]:
        """Возвращает события, соответствующие условию."""
        if predicate is None:
            return [event.copy() for event in self._events]

        return [
            event.copy()
            for event in self._events
            if predicate(event.copy())
        ]

    @property
    def events(self) -> list[dict]:
        """Возвращает копию списка событий."""
        return [event.copy() for event in self._events]
