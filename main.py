"""Точка входа приложения Schedule Manager."""

import argparse
import json
from datetime import date
from pathlib import Path

from schedule_manager.analyzers.analysis import (
    group_events_by_day,
    total_time_by_category,
)
from schedule_manager.factories.filters import (
    create_date_filter,
    create_category_filter,
    create_title_filter,
)
from schedule_manager.logger import setup_logger
from schedule_manager.pipeline.processor import process_schedule


def validate_date(value: str) -> str:
    """Проверяет корректность даты, переданной через CLI."""
    try:
        date.fromisoformat(value)
    except ValueError as error:
        raise argparse.ArgumentTypeError(
            "Дата должна иметь формат ГГГГ-ММ-ДД."
        ) from error

    return value


def validate_text(value: str) -> str:
    """Проверяет, что текстовый аргумент не пустой."""
    if not value.strip():
        raise argparse.ArgumentTypeError(
            "Значение не должно быть пустым."
        )

    return value.strip()


def create_parser() -> argparse.ArgumentParser:
    """Создаёт парсер аргументов командной строки."""
    parser = argparse.ArgumentParser(
        description="Система управления расписанием событий."
    )

    parser.add_argument(
        "-i", "--input",
        type=Path,
        required=True,
        help="Путь к JSON-файлу с расписанием.",
    )

    parser.add_argument(
        "-o", "--output",
        type=Path,
        default=Path("data/output.json"),
        help="Путь для сохранения результата.",
    )

    parser.add_argument(
        "-m", "--mode",
        choices=["process", "analyze", "stats"],
        default="process",
        help="Режим обработки расписания.",
    )

    parser.add_argument(
        "-v", "--verbose",
        action="store_true",
        help="Включить подробное логирование.",
    )

    parser.add_argument(
        "--category",
        type=validate_text,
        help="Фильтр по категории событий.",
    )

    parser.add_argument(
        "--title",
        type=validate_text,
        help="Поиск событий по названию.",
    )

    parser.add_argument(
        "--after-date",
        type=validate_date,
        help="Показать события после указанной даты.",
    )

    return parser


def build_filters(args: argparse.Namespace) -> list:
    """Создаёт список фильтров на основе аргументов CLI."""
    filters = []

    if args.category:
        filters.append(create_category_filter(args.category))

    if args.title:
        filters.append(create_title_filter(args.title))

    if args.after_date:
        filters.append(create_date_filter(args.after_date))

    return filters


def create_result(
    mode: str,
    events: list[dict],
    overlaps: list[tuple[dict, dict]],
) -> dict:
    """Формирует результат в зависимости от выбранного режима."""

    if mode == "process":
        return {
            "events": events,
            "overlaps": overlaps,
        }

    if mode == "analyze":
        return {
            "events_by_day": group_events_by_day(events),
            "overlaps": overlaps,
        }

    if mode == "stats":
        return {
            "event_count": len(events),
            "total_duration": sum(
                event["duration"] for event in events
            ),
            "time_by_category": total_time_by_category(events),
        }

    raise ValueError(f"Неизвестный режим: {mode}")


def main() -> int:
    """Запускает приложение."""
    parser = create_parser()
    args = parser.parse_args()

    logger = setup_logger(verbose=args.verbose)

    try:
        filters = build_filters(args)

        events, overlaps = process_schedule(
            args.input,
            filters=filters,
            logger=logger,
        )

        result = create_result(
            args.mode,
            events,
            overlaps,
        )

        args.output.parent.mkdir(parents=True, exist_ok=True)

        with args.output.open("w", encoding="utf-8") as file:
            json.dump(
                result,
                file,
                ensure_ascii=False,
                indent=4,
            )

        logger.info("Результат сохранён в файл: %s", args.output)

        return 0

    except FileNotFoundError:
        logger.error("Входной файл не найден: %s", args.input)
        return 1

    except IsADirectoryError:
        logger.error("Указан путь к директории вместо файла.")
        return 1

    except json.JSONDecodeError:
        logger.error("Входной файл содержит некорректный JSON.")
        return 3

    except ValueError as error:
        logger.error("Некорректные данные: %s", error)
        return 3

    except OSError as error:
        logger.error("Ошибка работы с файлами: %s", error)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())