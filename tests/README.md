# Проверки

## Ручное тестирование

- [Тест-кейсы Лобычевой Л.С.](manual/test-cases/lobycheva.md)
- [Первоначальный прогон](manual/test-results/lobycheva-run-01.md)
- [Повторная проверка](manual/test-results/lobycheva-run-02.md)
- [Регрессионная проверка](manual/test-results/lobycheva-run-03.md)

Подготовлено 15 тест-кейсов. Сквозной тест-кейс TC-E2E-01 представлен под идентификатором TC-15.

## Дефекты

- [BUG-01. Неполное сообщение при авторизации заблокированного пользователя](https://github.com/Limaraa/learning-materials-system/issues/9) – устранён и закрыт.

## Автоматизированное тестирование

Разработано 13 автоматизированных проверок: 12 модульных и одна интеграционная.

### Структура

- [test_authorization.py](automated/test_authorization.py) – семь проверок авторизации.
- [test_create_account.py](automated/test_create_account.py) – пять проверок создания учётной записи.
- [test_integration.py](automated/test_integration.py) – проверка взаимодействия программных модулей.

### Тестовое окружение

- Python 3.13.0.
- pytest 9.2.0.
- [Файл зависимостей requirements-dev.txt](../requirements-dev.txt).
- [Конфигурация pytest.ini](../pytest.ini).

Для подготовки окружения выполнить из корня репозитория в PowerShell:

```powershell
python -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements-dev.txt
```

### Запуск тестов

Полный набор:

```powershell
.venv\Scripts\python.exe -m pytest -q
```

Smoke-тесты:

```powershell
.venv\Scripts\python.exe -m pytest -m smoke -q
```

Тесты без smoke:

```powershell
.venv\Scripts\python.exe -m pytest -m "not smoke" -q
```

Интеграционный тест:

```powershell
.venv\Scripts\python.exe -m pytest -m integration -v
```

### Связь с ручными тест-кейсами

| TC | ФТ | UC | Автоматизированный тест |
|---|---|---|---|
| TC-01 – TC-03 | ФТ-1, ФТ-2 | UC-1 | test_authorize_success |
| TC-04, TC-05 | ФТ-1 | UC-1 | test_authorize_invalid_credentials |
| TC-06 | ФТ-1 | UC-1 | test_authorize_empty_fields |
| TC-07 | ФТ-1 | UC-1 | test_authorize_blocked_user |
| TC-08 | ФТ-3, ФТ-4 | UC-2 | test_create_account_success |
| TC-09 | ФТ-3 | UC-2 | test_create_account_duplicate_email |
| TC-10 | ФТ-3 | UC-2 | test_create_account_invalid_email |
| TC-11 | ФТ-4 | UC-2 | test_create_account_invalid_role |
| TC-12 | ФТ-3 | UC-2 | test_create_account_empty_field |
| TC-15 | ФТ-1, ФТ-3, ФТ-4 | UC-1, UC-2 | test_create_and_authorize |

Модульные тесты проверяют программную логику без взаимодействия с консольным меню. Интеграционный тест проверяет основные шаги сценария TC-15 через общий программный модуль.

TC-13 и TC-14 остаются ручными проверками.

### Особенности тестирования

Используются фикстуры, параметризация и демонстрационные тестовые данные. Состояние хранилища изолируется между проверками. В интеграционном тесте исходное состояние хранилища восстанавливается после выполнения.

### Результаты локальных проверок

| Набор | Пройдено | Не пройдено |
|---|---:|---:|
| Полный | 13 | 0 |
| Smoke | 4 | 0 |
| Без smoke | 9 | 0 |
| Интеграционный | 1 | 0 |

## Контейнеризация автотестов

Для выполнения существующих автотестов используется отдельный тестовый образ на основе [Dockerfile.test](../Dockerfile.test).

Сборка тестового образа из корня репозитория:

```powershell
docker build -f Dockerfile.test -t learning-materials-tests:1.0 .
```

Запуск полного набора тестов:

```powershell
docker run --rm learning-materials-tests:1.0
$LASTEXITCODE
```

Ожидаемый результат – успешное выполнение 13 автотестов и код завершения 0.

Фактический результат: 13 тестов пройдено за 5,85 секунды, код завершения 0.

## Непрерывная интеграция и доставка

Для GitHub Actions настроено четыре workflow. Среда выполнения – Ubuntu 24.04.

| Workflow | Событие | Проверки |
|---|---|---|
| [Feature tests](../.github/workflows/features.yml) | Push в `feature/**` | Тесты без smoke |
| [PR quality](../.github/workflows/pr.yml) | Pull Request в main | Полный набор |
| [Smoke main](../.github/workflows/smoke.yml) | Push в main | Smoke-тесты |
| [Docker delivery](../.github/workflows/docker-delivery.yml) | Pull Request и push в main | Контейнерные автотесты и проверка рабочего образа |

Workflow Docker delivery выполняет полный набор автотестов в тестовом контейнере, сборку рабочего образа и smoke-проверку консольного приложения.

Для слияния изменений с основной веткой main обязательны проверки `quality` и `verify-image`.

Публикация рабочего образа в GHCR выполняется только после успешной проверки при push в main.

## Проверка отказа Docker CI

В демонстрационной ветке временно изменена команда запуска рабочего контейнера. Обязательная проверка verify-image завершилась ошибкой, слияние было заблокировано.

После восстановления Dockerfile повторные проверки завершились успешно. Демонстрационный Pull Request закрыт без слияния.

- [Неуспешная проверка образа](https://github.com/Limaraa/learning-materials-system/actions/runs/52832713411).
- [Успешная повторная проверка](https://github.com/Limaraa/learning-materials-system/actions/runs/52833252420).
- [Успешная проверка и публикация рабочего образа](https://github.com/Limaraa/learning-materials-system/actions/runs/52833971507).

[История выполнения GitHub Actions](https://github.com/Limaraa/learning-materials-system/actions).

[Описание архитектуры контейнеризации и доставки](../projects/docs/container-delivery.md).