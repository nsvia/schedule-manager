
"""Тестирование интерфейса командной строки."""

import argparse
import json
import sys

import pytest

from main import (
    create_parser,
    build_filters,
    create_result,
    main,
)


def make_event():
    return {
        "title": "Рабочая встреча",
        "date": "2026-03-20",
        "time": "09:00",
        "duration": 60,
        "category": "работа",
    }


def test_parser_arguments():
    parser = create_parser()

    args = parser.parse_args([
        "-i", "data/schedule.json",
        "-o", "result.json",
        "-m", "analyze",
        "-v",
    ])

    assert args.input.name == "schedule.json"
    assert args.output.name == "result.json"
    assert args.mode == "analyze"
    assert args.verbose is True

    default_args = parser.parse_args(["--input", "data/schedule.json"])

    assert default_args.mode == "process"
    assert default_args.verbose is False
    assert default_args.output == parser.get_default("output")


def test_parser_validation():
    parser = create_parser()

    with pytest.raises(SystemExit):
        parser.parse_args([])

    with pytest.raises(SystemExit):
        parser.parse_args([
            "--input", "data/schedule.json",
            "--after-date", "не дата",
        ])


def test_build_filters():
    args = argparse.Namespace(
        category="работа",
        title="встреча",
        after_date="2026-03-19",
    )

    filters = build_filters(args)

    assert len(filters) == 3
    assert all(filter_function(make_event()) for filter_function in filters)

    empty_args = argparse.Namespace(
        category=None,
        title=None,
        after_date=None,
    )

    assert build_filters(empty_args) == []


@pytest.mark.parametrize(
    ("mode", "expected_keys"),
    [
        ("process", {"events", "overlaps"}),
        ("analyze", {"events_by_day"}),
        ("stats", {"event_count", "total_duration", "time_by_category"}),
    ],
)
def test_create_result(mode, expected_keys):
    result = create_result(mode, [make_event()], [])

    assert expected_keys.issubset(result.keys())


def test_create_result_rejects_unknown_mode():
    with pytest.raises(ValueError):
        create_result("unknown", [], [])


def test_main_saves_result(tmp_path, monkeypatch):
    input_file = tmp_path / "schedule.json"
    output_file = tmp_path / "result.json"

    input_file.write_text(
        json.dumps([make_event()], ensure_ascii=False),
        encoding="utf-8",
    )

    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr(sys, "argv", [
        "main.py",
        "-i", str(input_file),
        "-o", str(output_file),
        "-m", "process",
    ])

    assert main() == 0
    assert output_file.exists()

    result = json.loads(output_file.read_text(encoding="utf-8"))

    assert len(result["events"]) == 1


@pytest.mark.parametrize(
    ("filename", "content", "expected_code"),
    [
        ("missing.json", None, 1),
        ("invalid.json", "{ неправильный JSON }", 3),
    ],
)
def test_main_handles_input_errors(tmp_path, monkeypatch, filename, content, expected_code):
    input_file = tmp_path / filename

    if content is not None:
        input_file.write_text(content, encoding="utf-8")

    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr(sys, "argv", [
        "main.py",
        "--input", str(input_file),
    ])

    assert main() == expected_code