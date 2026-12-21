
"""Класс и функция для обработки расписания."""

import logging
from pathlib import Path
from typing import Callable

from schedule_manager.models.schedule import Schedule
from schedule_manager.factories.filters import create_pipeline
from schedule_manager.analyzers.analysis import find_overlapping_events


class SchedulePipeline:
    """Конвейер загрузки и обработки расписания."""

    def __init__(
        self,
        input_path: str | Path,
        filters: list[Callable[[dict], bool]] | None = None,
        logger: logging.Logger | None = None,
    ):
        self.input_path = input_path
        self.filters = filters if filters is not None else []
        self.logger = logger

    def run(self) -> tuple[list[dict], list[tuple[dict, dict]]]:
        """Загружает, фильтрует, сортирует расписание и ищет пересечения."""
        if self.logger is not None:
            self.logger.info("Загрузка расписания из файла: %s", self.input_path)

        schedule = Schedule.from_json(self.input_path)

        if self.logger is not None:
            self.logger.info("Загружено событий: %d", len(schedule))

        event_filter = create_pipeline(self.filters)
        filtered_events = schedule(event_filter)

        if self.logger is not None:
            self.logger.info(
                "После фильтрации осталось событий: %d",
                len(filtered_events),
            )

        sorted_events = sorted(
            filtered_events,
            key=lambda event: (event["date"], event["time"]),
        )

        if self.logger is not None:
            self.logger.debug("События отсортированы по дате и времени.")

        overlaps = find_overlapping_events(sorted_events)

        if self.logger is not None:
            self.logger.info("Найдено пересечений: %d", len(overlaps))

        return sorted_events, overlaps


def process_schedule(
    input_path: str | Path,
    filters: list[Callable[[dict], bool]] | None = None,
    logger: logging.Logger | None = None,
) -> tuple[list[dict], list[tuple[dict, dict]]]:
    """Запускает конвейер обработки расписания."""
    pipeline = SchedulePipeline(input_path, filters, logger)
    return pipeline.run()
