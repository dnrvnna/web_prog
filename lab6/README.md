
Язык: Python 3.11
Фреймворк: FastAPI, Uvicorn
Контейнеризация: Docker, Docker Compose

### Как запустить

1. Выполните из корня репозитория

   ```bash
   cd lab6
   cp .env.example .env
   docker compose up --build -d
   docker compose exec web alembic upgrade head
   ```

2. Откройте Swagger по адресу <http://localhost:8006/docs>.

Для остановки выполните `docker compose down` из папки `lab6`.

## Лабораторная 6

Выполненные задачи:
1. JWT-аутентификация: Реализованы эндпоинты `/auth/register` и `/auth/login`. Пароли хэшируются с помощью `bcrypt`.
2. Защищенные роуты: Эндпоинт `/auth/me` возвращает профиль текущего пользователя. Доступ к нему возможен только с валидным JWT-токеном.
3. Миграции БД: Настроен Alembic. Создана миграция для таблицы `users`, которая применяется командой `alembic upgrade head`.
4. Параметризованные запросы: Все запросы к БД через SQLAlchemy используют параметризацию, что защищает от SQL-инъекций.

### Скриншоты:
![Успешная регистрация](screens/reg.png)
![Успешный логин и получение токена](screens/login.png)
![Доступ к защищенному профилю /auth/me](screens/auth_me.png)

### Как проверить:
1. Зарегистрируйте пользователя через `POST /auth/register`.
2. Выполните вход через `POST /auth/login`, скопируйте `access_token`.
3. Нажмите кнопку Authorize в Swagger и вставьте токен.
4. Проверьте `GET /auth/me` — должен вернуться профиль пользователя.

