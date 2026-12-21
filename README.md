# Schedule Manager

Консольное приложение для управления расписанием событий. Программа позволяет загружать расписание из JSON-файла, фильтровать и сортировать события, находить временные пересечения и формировать статистику.

## Возможности

- Загрузка расписания из JSON-файла.
- Фильтрация событий по дате, категории и названию.
- Объединение нескольких фильтров в один конвейер.
- Сортировка событий по дате и времени.
- Поиск пересекающихся событий.
- Группировка событий по дням.
- Подсчёт общего времени по категориям.
- Три режима работы командной строки.
- Логирование работы приложения.
- Обработка ошибок при работе с файлами.

## Технологии

- Python 3.12+
- argparse
- pathlib
- JSON
- logging
- pytest
- coverage
- cProfile
- timeit

## Установка

Клонируйте репозиторий:

```bash
git clone https://github.com/nsvia/schedule-manager
cd schedule-manager
```

Создайте виртуальное окружение:

```bash
python -m venv .venv
```

Активируйте его в Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Установите зависимости и проект:

```bash
python -m pip install -r requirements.txt
python -m pip install -e .
```

## Формат входных данных

Расписание хранится в JSON-файле в виде списка событий.

Пример события:

```json
{
    "title": "Встреча с руководителем",
    "date": "2026-03-20",
    "time": "12:00",
    "duration": 60,
    "category": "работа"
}
```

Поля события:

| Поле | Тип | Описание |
|---|---|---|
| title | string | Название события |
| date | string | Дата в формате ГГГГ-ММ-ДД |
| time | string | Время начала события |
| duration | integer | Продолжительность в минутах |
| category | string | Категория события |

## Использование CLI

Общий формат запуска:

```bash
python main.py --input data/schedule.json
```

### Аргументы командной строки

| Аргумент | Назначение |
|---|---|
| `--input` | Путь к входному JSON-файлу (обязательный) |
| `--output` | Путь для сохранения результата |
| `--mode` | Режим работы: process, analyze или stats |
| `--verbose` | Включение подробного логирования |
| `--category` | Фильтрация по категории |
| `--title` | Поиск по названию события |
| `--after-date` | Фильтрация событий после указанной даты |

По умолчанию используется режим `process`, а результат сохраняется в `data/output.json`.

### Примеры запуска

**1. Обработка расписания:**

```bash
python main.py --input data/schedule.json --mode process
```

**2. Анализ событий по дням:**

```bash
python main.py --input data/schedule.json --mode analyze
```

**3. Получение статистики:**

```bash
python main.py --input data/schedule.json --mode stats
```

**4. Фильтрация по категории:**

```bash
python main.py --input data/schedule.json --mode process --category "работа"
```

**5. Поиск событий по названию:**

```bash
python main.py --input data/schedule.json --mode process --title "встреча"
```

**6. Фильтрация по дате с подробным логированием:**

```bash
python main.py --input data/schedule.json --mode process --after-date "2026-03-19" --verbose
```

## Режимы работы

### process

Выполняет загрузку, фильтрацию и сортировку событий, а также поиск пересечений.

Результат содержит:

- `events` — отсортированные события;
- `overlaps` — найденные пересечения.

### analyze

Группирует события по дням и отображает найденные пересечения.

### stats

Формирует статистику:

- количество событий;
- общая продолжительность;
- суммарное время по категориям.

## Структура проекта

```text
schedule-manager/
├── data/
│   └── schedule.json
├── examples/
│   └── demo_usage.sh
├── profiling/
│   ├── profile_schedule.py
│   └── benchmark.py
├── src/
│   └── schedule_manager/
│       ├── __init__.py
│       ├── logger.py
│       ├── models/
│       │   ├── __init__.py
│       │   └── schedule.py
│       ├── factories/
│       │   ├── __init__.py
│       │   └── filters.py
│       ├── decorators/
│       │   ├── __init__.py
│       │   └── tools.py
│       ├── analyzers/
│       │   ├── __init__.py
│       │   └── analysis.py
│       └── pipeline/
│           ├── __init__.py
│           └── processor.py
├── tests/
│   ├── test_schedule.py
│   ├── test_factories.py
│   ├── test_decorators.py
│   ├── test_analyzers.py
│   ├── test_pipeline.py
│   ├── test_logger.py
│   └── test_main.py
├── main.py
├── pyproject.toml
├── pytest.ini
├── requirements.txt
├── .gitignore
├── LICENSE
└── README.md
```

## Тестирование

Запуск всех тестов:

```bash
python -m pytest -v
```

Проверка покрытия:

```bash
python -m coverage run --source=schedule_manager,main -m pytest
python -m coverage report -m
```

Результаты тестирования:

- Успешно пройдено **63 теста**.
- Покрытие кода составляет **93%**.

## Профилирование

Профилирование основного конвейера:

```bash
python profiling/profile_schedule.py
```

Сравнение времени выполнения функций:

```bash
python profiling/benchmark.py
```

Для анализа производительности используются `cProfile` и `timeit`.

## Логирование

Приложение использует модуль `logging`.

Сообщения выводятся в консоль и записываются в файл `data/app.log`.

Флаг `--verbose` включает подробный вывод сообщений уровня DEBUG.

## Автор

Автор: Пахорукова Анастасия  
Группа: ИТ-3  
Репозиторий: https://github.com/nsvia/schedule-manager
