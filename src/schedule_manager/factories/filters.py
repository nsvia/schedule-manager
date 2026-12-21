"""Фабричные функции для создания фильтров расписания."""

from datetime import date
from typing import Callable


def create_date_filter(after_date: str) -> Callable[[dict], bool]:
    """Создаёт фильтр для поиска событий после указанной даты."""
    try:
        comparison_date = date.fromisoformat(after_date)
    except (TypeError, ValueError) as error:
        raise ValueError(
            "Дата фильтра должна иметь формат ГГГГ-ММ-ДД."
        ) from error

    def date_filter(event: dict) -> bool:
        event_date = date.fromisoformat(event["date"])
        return event_date > comparison_date

    return date_filter


def create_category_filter(category: str) -> Callable[[dict], bool]:
    """Создаёт фильтр для поиска событий по категории."""
    if not isinstance(category, str) or not category.strip():
        raise ValueError("Категория не может быть пустой.")

    target_category = category.strip().casefold()

    def category_filter(event: dict) -> bool:
        event_category = event["category"].strip().casefold()
        return event_category == target_category

    return category_filter


def create_title_filter(keyword: str) -> Callable[[dict], bool]:
    """Создаёт фильтр для поиска событий по названию."""
    if not isinstance(keyword, str) or not keyword.strip():
        raise ValueError("Ключевое слово не может быть пустым.")

    target_keyword = keyword.strip().casefold()

    def title_filter(event: dict) -> bool:
        event_title = event["title"].casefold()
        return target_keyword in event_title

    return title_filter


def create_pipeline(
    filters: list[Callable[[dict], bool]]
) -> Callable[[dict], bool]:
    """Создаёт общий фильтр из нескольких отдельных фильтров."""

    def pipeline(event: dict) -> bool:
        return all(filter_function(event) for filter_function in filters)

    return pipeline