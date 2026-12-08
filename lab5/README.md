
Язык: Python 3.11
Фреймворк: FastAPI, Uvicorn
Контейнеризация: Docker, Docker Compose

### Как запустить

1. Выполните из корня репозитория

   ```bash
   cd lab5
   cp .env.example .env
   docker compose up --build -d
   ```

2. При первом запуске создайте таблицу для API

   ```bash
   docker compose exec web python -c "from app.core.database import engine; from app.models.database import Base; Base.metadata.create_all(bind=engine)"
   ```

3. Откройте Swagger по адресу <http://localhost:8005/docs>.

Для остановки выполните `docker compose down` из папки `lab5`.

## Лабораторная 5

![Результат запуска тестов](screens/tests.png)

Выполненные задачи:
1. Unit-тесты для бизнес логики
- Тестирование создания продукта
- Тестирование обработки ошибки "Продукт не найден"
- Использование "MagicMock" для изоляции от бд
(тестирую логику)

2. Integration-тесты
- Проверка эндпоинта "/"
- Создание продукта
- Валидация: отрицательная цена
- Бизнес-правило: название из цифр
- Получение несуществующего ID

3. Тестовое окружение
- Настроен conftest.py с использованием SQLite in-memory
- Таблицы создаются перед каждым тестом и удаляются после (изоляция)

Для подавления предупреждений сторонних библиотек настроен файл pytest.ini


### Как запустить тесты
1. Перейдите в папку `lab5` и скопируйте `.env.example` в `.env`, если `.env` ещё отсутствует. Тесты используют SQLite в памяти.
2. Создайте и активируйте виртуальное окружение в командной строке Windows
    ```cmd
    python -m venv venv
    venv\Scripts\activate
    ```
3. Установите зависимости
    ```bash
    pip install -r requirements.txt
    ```
4. Запустите тесты с покрытием
    ```bash
    pytest --cov=app tests/
    ```
