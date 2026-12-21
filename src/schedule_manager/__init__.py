"""Schedule Manager — система управления расписанием."""

__version__ = "1.0.0"

from .models import Schedule
from .factories import (
    create_date_filter,
    create_category_filter,
    create_title_filter,
    create_pipeline,
)
from .analyzers import (
    ScheduleAnalyzer,
    find_overlapping_events,
    group_events_by_day,
    total_time_by_category,
)
from .pipeline import SchedulePipeline, process_schedule
from .decorators import (
    log_calls,
    count_calls,
    retry,
)

__all__ = [
    "__version__",
    "Schedule",
    "create_date_filter",
    "create_category_filter",
    "create_title_filter",
    "create_pipeline",
    "ScheduleAnalyzer",
    "find_overlapping_events",
    "group_events_by_day",
    "total_time_by_category",
    "SchedulePipeline",
    "process_schedule",
    "log_calls",
    "count_calls",
    "retry",
]
