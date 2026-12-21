"""Тестирование системы логирования."""

import logging

from schedule_manager.logger import setup_logger


def test_setup_logger_creates_logger_and_writes_to_file(tmp_path):
    log_file = tmp_path / "logs" / "app.log"

    logger = setup_logger(verbose=True, log_file=log_file)
    logger.info("Проверка логирования")

    for handler in logger.handlers:
        handler.flush()

    content = log_file.read_text(encoding="utf-8")

    assert isinstance(logger, logging.Logger)
    assert logger.name == "schedule_manager"
    assert "Проверка логирования" in content
    assert "INFO" in content


def test_verbose_changes_console_level(tmp_path):
    logger = setup_logger(
        verbose=True,
        log_file=tmp_path / "debug.log",
    )

    console_handler = next(
        handler
        for handler in logger.handlers
        if type(handler) is logging.StreamHandler
    )

    assert console_handler.level == logging.DEBUG