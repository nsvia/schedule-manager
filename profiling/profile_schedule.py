"""Профилирование обработки расписания."""

import cProfile
import pstats
from pathlib import Path

from schedule_manager.pipeline.processor import process_schedule


def main():
    """Запускает профилирование основного конвейера."""

    input_path = Path("data/schedule.json")
    output_path = Path("profiling/schedule.prof")

    if not input_path.is_file():
        raise FileNotFoundError(
            f"Файл расписания не найден: {input_path}"
        )

    profiler = cProfile.Profile()
    profiler.runcall(process_schedule, input_path)

    profiler.dump_stats(output_path)

    statistics = pstats.Stats(profiler)
    statistics.strip_dirs()
    statistics.sort_stats("cumulative")

    print("\nТоп-5 функций по накопленному времени:")
    statistics.print_stats(5)


if __name__ == "__main__":
    main()