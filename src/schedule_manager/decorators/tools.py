"""Декораторы для управления вызовами функций."""

import logging
from functools import wraps
from typing import Any, Callable


def log_calls(func: Callable[..., Any]) -> Callable[..., Any]:
    """Записывает информацию о вызове функции и её результате."""

    @wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        result = func(*args, **kwargs)

        logging.getLogger("schedule_manager").info(
            "[LOG] %s(args=%s, kwargs=%s) -> %s",
            func.__name__,
            args,
            kwargs,
            result,
        )

        return result

    return wrapper


def count_calls(func: Callable[..., Any]) -> Callable[..., Any]:
    """Подсчитывает количество вызовов функции."""

    @wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        wrapper.call_count += 1
        return func(*args, **kwargs)

    wrapper.call_count = 0

    return wrapper


def retry(times: int = 3) -> Callable:
    """Повторяет вызов функции при возникновении исключения."""

    if (
        not isinstance(times, int)
        or isinstance(times, bool)
        or times <= 0
    ):
        raise ValueError("Количество попыток должно быть положительным целым числом.")

    def decorator(func: Callable[..., Any]) -> Callable[..., Any]:

        @wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            logger = logging.getLogger("schedule_manager")

            for attempt in range(1, times + 1):
                try:
                    return func(*args, **kwargs)

                except Exception as error:
                    logger.warning(
                        "[RETRY] Попытка %d/%d не удалась: %s",
                        attempt,
                        times,
                        error,
                    )

                    if attempt == times:
                        raise

        return wrapper

    return decorator