#!/bin/bash

# Обработка и сортировка расписания
python main.py \
    --input data/schedule.json \
    --output data/output.json \
    --mode process

# Анализ расписания по дням
python main.py \
    --input data/schedule.json \
    --output data/analyze.json \
    --mode analyze

# Получение статистики
python main.py \
    --input data/schedule.json \
    --output data/stats.json \
    --mode stats

# Фильтрация по категории
python main.py \
    --input data/schedule.json \
    --output data/work.json \
    --mode process \
    --category "работа"

# Поиск по названию
python main.py \
    --input data/schedule.json \
    --output data/meetings.json \
    --mode process \
    --title "встреча"

# Фильтрация по дате с подробным логированием
python main.py \
    --input data/schedule.json \
    --output data/future.json \
    --mode process \
    --after-date "2026-03-19" \
    --verbose