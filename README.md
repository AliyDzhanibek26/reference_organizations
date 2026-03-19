# Справочник Организаций — REST API

FastAPI + Pydantic + SQLAlchemy + Alembic + PostgreSQL

## Запуск

```bash
cp .env.example .env
docker compose up --build
```

- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## Аутентификация

Все запросы требуют заголовок `X-API-Key`. Значение ключа задаётся в `.env`.

## Эндпоинты

| Метод | Путь | Описание |
|-------|------|----------|
| GET | `/api/v1/organizations/in-building/{id}` | Организации в здании |
| GET | `/api/v1/organizations/by-activity/{id}` | По виду деятельности (рекурсивно, до 3 уровней) |
| GET | `/api/v1/organizations/geo/radius` | Геопоиск по радиусу (км) |
| GET | `/api/v1/organizations/geo/rectangle` | Геопоиск по прямоугольной области |
| GET | `/api/v1/organizations/search?name=` | Поиск по названию |
| GET | `/api/v1/organizations/{id}` | Карточка организации |
| GET | `/api/v1/buildings/` | Список зданий |

## Структура БД

```
buildings            — адрес, широта, долгота
activities           — дерево деятельностей (max 3 уровня)
organizations        — название, здание, телефоны, деятельности
phone_numbers        — номера телефонов организации
organization_activity — M2M организации и деятельности
```

## Остановить / сбросить данные

```bash
docker compose down        # остановить
docker compose down -v     # остановить + удалить volumes
```
