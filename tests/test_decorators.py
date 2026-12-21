"""Тестирование декораторов."""

import pytest

from schedule_manager.decorators import (
    log_calls,
    count_calls,
    retry,
)
from schedule_manager.logger import setup_logger


def test_log_calls_records_function_call(tmp_path):
    log_file = tmp_path / "decorators.log"
    logger = setup_logger(log_file=log_file)

    @log_calls
    def add(a, b):
        return a + b

    result = add(5, 3)

    for handler in logger.handlers:
        handler.flush()

    content = log_file.read_text(encoding="utf-8")

    assert result == 8
    assert "add" in content
    assert "5" in content
    assert "8" in content


def test_count_calls_counts_invocations():
    @count_calls
    def greet():
        return "Привет!"

    greet()
    greet()
    greet()

    assert greet.call_count == 3


def test_count_calls_preserves_result():
    @count_calls
    def multiply(a, b):
        return a * b

    assert multiply(4, 5) == 20
    assert multiply.call_count == 1


def test_retry_succeeds_after_failures(tmp_path):
    logger = setup_logger(log_file=tmp_path / "retry.log")

    attempts = []

    @retry(times=3)
    def unstable_function():
        attempts.append(1)

        if len(attempts) < 3:
            raise ValueError("Временная ошибка")

        return "Успешно"

    result = unstable_function()

    for handler in logger.handlers:
        handler.flush()

    assert result == "Успешно"
    assert len(attempts) == 3


def test_retry_raises_after_all_attempts(tmp_path):
    logger = setup_logger(log_file=tmp_path / "failed_retry.log")

    attempts = []

    @retry(times=2)
    def failing_function():
        attempts.append(1)
        raise RuntimeError("Ошибка выполнения")

    with pytest.raises(RuntimeError, match="Ошибка выполнения"):
        failing_function()

    for handler in logger.handlers:
        handler.flush()

    content = (tmp_path / "failed_retry.log").read_text(
        encoding="utf-8"
    )

    assert len(attempts) == 2
    assert "Попытка 1/2" in content
    assert "Попытка 2/2" in content


def test_retry_rejects_zero_attempts():
    with pytest.raises(ValueError):
        retry(times=0)


def test_retry_rejects_boolean_attempts():
    with pytest.raises(ValueError):
        retry(times=True)