
Язык: Python 3.11
Фреймворк: FastAPI, Uvicorn
Контейнеризация: Docker, Docker Compose

https://localhost/docs


## Лабораторная 8

Выполненные задачи:
1. **Nginx как reverse proxy**: Настроен Nginx, который принимает запросы на портах 80 и 443 и перенаправляет их в контейнер `web`.
2. **HTTPS**: Создан self-signed сертификат, настроен SSL в Nginx. Все HTTP-запросы перенаправляются на HTTPS.
3. **CORS**: Настроен middleware для разрешения запросов с фронтенда.
4. **Защита от SQL-инъекций**: Все запросы к БД через SQLAlchemy (параметризованные).
5. **Миграции**: Схема БД управляется через Alembic, миграции применены командой `alembic upgrade head`.


### Скриншоты:
![Swagger через HTTPS](screens/https.png)
![Статус контейнеров](screens/ps.png)

Для запуска HTTPS необходимо сгенерировать self-signed сертификат в папке nginx/ командой:
`openssl req -x509 -nodes -days 365 -newkey rsa:2048 -keyout nginx.key -out nginx.crt`
