# Отчет по лабораторной работе №8

## Задание 1. Тесты
- `pytest -m "not integration"` проходит без БД (используются fake-репозитории).
- `pytest` (все тесты) проходит с SQLite.
- Все 7 критериев из обязательной части выполнены.

### Покрытие
```bash
pytest --cov=app.service --cov-report=term-missing