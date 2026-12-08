
Язык: Python 3.11
Фреймворк: FastAPI, Uvicorn
Контейнеризация: Docker, Docker Compose

### Как запустить

1. Выполните из корня репозитория

   ```bash
   cd lab4
   cp .env.example .env
   docker compose up -d db
   ```

2. Проверьте готовность PostgreSQL командой `docker compose exec db pg_isready -h 127.0.0.1 -U postgres -d webprog`. Если PostgreSQL ещё запускается, повторите проверку, пока не появится `accepting connections`.
3. Запустите приложение командой `docker compose up --build -d`.
4. Откройте Swagger по адресу <http://localhost:8004/docs>.

Для остановки выполните `docker compose down` из папки `lab4`.

## Лабораторная 4

![Два работающих контейнера](screens/1.png)
![Сохранение данных при перезапуске приложения](screens/2.png)

1. Появилась чёткая структура проекта
2. Данные сохраняются в базу данных
![PostgresSQL](screens/3.png)
