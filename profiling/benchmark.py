"""Сравнение времени выполнения фабрик фильтров и режимов приложения."""

import sys
import timeit
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from main import create_result
from schedule_manager.models import Schedule
from schedule_manager.factories.filters import (
    create_category_filter,
    create_title_filter,
)


ITERATIONS = 1_000
REPEATS = 5


def measure(label: str, operation) -> None:
    """Измеряет время выполнения операции."""

    results = timeit.repeat(
        operation,
        number=ITERATIONS,
        repeat=REPEATS,
    )

    best_time = min(results)
    average_time = best_time / ITERATIONS

    print(
        f"{label:<35} "
        f"{best_time:.6f} сек. "
        f"({average_time * 1_000:.6f} мс/вызов)"
    )


def main() -> None:
    """Запускает сравнительные измерения."""

    schedule = Schedule.from_json(Path("data/schedule.json"))
    events = schedule.events

    overlaps = []

    print("Сравнение фабрик фильтров:")
    measure(
        "create_category_filter",
        lambda: create_category_filter("работа"),
    )
    measure(
        "create_title_filter",
        lambda: create_title_filter("встреча"),
    )

    print("\nСравнение режимов формирования результата:")
    measure(
        "Режим process",
        lambda: create_result("process", events, overlaps),
    )
    measure(
        "Режим analyze",
        lambda: create_result("analyze", events, overlaps),
    )
    measure(
        "Режим stats",
        lambda: create_result("stats", events, overlaps),
    )


if __name__ == "__main__":
    main()