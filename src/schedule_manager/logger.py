"""Настройка системы логирования приложения."""

import logging
from pathlib import Path


def setup_logger(
    verbose: bool = False,
    log_file: str | Path = "data/app.log",
) -> logging.Logger:
    """Настраивает вывод сообщений в консоль и файл."""

    logger = logging.getLogger("schedule_manager")
    logger.setLevel(logging.DEBUG)
    logger.propagate = False

    # Удаляем предыдущие обработчики, чтобы не дублировать сообщения.
    for handler in logger.handlers[:]:
        logger.removeHandler(handler)
        handler.close()

    formatter = logging.Formatter(
        "%(asctime)s | %(levelname)s | %(message)s"
    )

    console_handler = logging.StreamHandler()
    console_handler.setLevel(
        logging.DEBUG if verbose else logging.INFO
    )
    console_handler.setFormatter(formatter)

    log_path = Path(log_file)
    log_path.parent.mkdir(parents=True, exist_ok=True)

    file_handler = logging.FileHandler(
        log_path,
        encoding="utf-8",
    )
    file_handler.setLevel(logging.DEBUG)
    file_handler.setFormatter(formatter)

    logger.addHandler(console_handler)
    logger.addHandler(file_handler)

    return logger