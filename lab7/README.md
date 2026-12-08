
Язык: Python 3.11
Фреймворк: FastAPI, Uvicorn
Контейнеризация: Docker, Docker Compose

### Как запустить

1. Выполните из корня репозитория

   ```bash
   cd lab7
   cp .env.example .env
   docker compose up --build -d
   docker compose exec web alembic upgrade head
   ```

2. Откройте Swagger по адресу <http://localhost:8007/docs>.

Для остановки выполните `docker compose down` из папки `lab7`.

## Лабораторная 7

Выполненные задачи:
1. Транзакции: Реализована операция перевода продукта от одного пользователя к другому. Используется with_for_update() для блокировки строки на время транзакции и rollback() при ошибке.

2. Оптимизация N+1: Для эндпоинта /products/with-owners используется joinedload, который выполняет один SQL-запрос с JOIN вместо N+1 запросов.

3. Индексы: Добавлены индексы на username, name и owner_id для ускорения поиска.

