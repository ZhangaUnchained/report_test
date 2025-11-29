# Task reports

CLI-инструмент для формирования отчётов по закрытым задачам на основе CSV-файлов.


## Запуск

```bash
python main.py --files examples/sample.csv --report performance
```

Будет выведена таблица со средним значением колонки `performance` по каждой позиции, отсортированная по эффективности.

## Добавление новых отчётов

Отчёты находятся в `task_reports/reports`, считывание данных вынесено в `task_reports/readers`, модель данных — в `task_reports/models.py`.
Чтобы добавить новый отчёт:
1. Создайте класс отчёта, реализующий интерфейс `Report` в `task_reports/reports`.
2. Зарегистрируйте его в `Application.__init__` (`task_reports/cli.py`).

## Тестирование

```bash
pytest
```
