"""Анализ расписания."""

from .analysis import (
    ScheduleAnalyzer,
    find_overlapping_events,
    group_events_by_day,
    total_time_by_category,
)

__all__ = [
    "ScheduleAnalyzer",
    "find_overlapping_events",
    "group_events_by_day",
    "total_time_by_category",
]