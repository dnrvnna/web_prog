
Язык: Python 3.11
Фреймворк: FastAPI, Uvicorn
Контейнеризация: Docker, Docker Compose

### Что нужно для запуска

- Docker и Docker Compose.
- OpenSSL для создания самоподписанного сертификата.

### Как запустить

1. Перейдите в папку лабораторной и создайте `.env` из примера

   ```bash
   cd lab8
   cp .env.example .env
   ```

2. Создайте сертификат и ключ для Nginx

   ```bash
   openssl req -x509 -nodes -days 365 -newkey rsa:2048 -subj '/CN=localhost' -addext 'subjectAltName=DNS:localhost' -keyout nginx/nginx.key -out nginx/nginx.crt
   ```

3. Запустите контейнеры и примените миграции

   ```bash
   docker compose up --build -d
   docker compose exec web alembic upgrade head
   ```

4. Откройте Swagger по адресу <https://localhost/docs>. Браузер может показать предупреждение о самоподписанном сертификате.

Для остановки выполните `docker compose down` из папки `lab8`.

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
