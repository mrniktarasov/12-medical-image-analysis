# Medical Image Analysis API

FastAPI-сервис для анализа медицинских изображений. Запускается через Docker Compose вместе с PostgreSQL.

## Запуск

Из **корня репозитория** (не из `app/`):

```bash
docker compose up --build
```

Или через скрипт:

```bash
bash start.sh
```

В фоне:

```bash
docker compose up --build -d
# или
bash start.sh -d
```

После первого запуска и при изменении схемы базы данных
необходимо применить миграции Alembic:

```bash
docker compose exec app alembic upgrade head
```

Остановка:

```bash
docker compose down
```

Переменные окружения берутся из `.env` в корне проекта (образец — `.env.example`).

Веса модели не копируются в Docker-образ: файл `CheckPoint_3/best_retina_resnet50_no_aug_v2.pth` монтируется в контейнер как `/srv/CheckPoint_3/best_retina_resnet50_no_aug_v2.pth`.

## Где развёрнуто

| Что | Адрес / имя |
|-----|-------------|
| API | http://localhost:8000 |
| Swagger (документация) | http://localhost:8000/docs |
| ReDoc | http://localhost:8000/redoc |

Порты задаются в `.env` (`APP_PORT`, `POSTGRES_PORT`).

Документация API (Swagger): http://localhost:8000/docs

## Примеры curl

```bash
# Информация о сервисе
curl http://localhost:8000/info

# Проверка здоровья
curl http://localhost:8000/health

# Загрузка изображения на инференс
curl -X POST http://localhost:8000/forward \
  -H "Authorization: Bearer <YOUR_JWT_TOKEN>" \
  -F "image=@/path/to/image.jpeg"
```

## Основные методы

| Метод | Путь | Описание |
|-------|------|----------|
| `GET` | `/info` | Информация о сервисе |
| `GET` | `/health` | Проверка состояния сервиса |
| `POST` | `/auth/register` | Регистрация пользователя |
| `POST` | `/auth/login` | Авторизация |
| `POST` | `/forward` | Загрузка изображения (`multipart/form-data`, поле `image`) и инференс |
| `GET` | `/history` | История запросов |
| `DELETE` | `/history` | Очистка всей истории |
| `DELETE` | `/history/{item_id}` | Удаление записи истории по id |

## Структура

```
app/
├── main.py          # точка входа FastAPI
├── api/             # роуты (эндпоинты)
├── schemas/         # Pydantic-схемы
├── services/        # бизнес-логика и инференс
├── db/              # SQLAlchemy и CRUD
└── core/            # конфиг, безопасность, Depends
```

## Тесты

Локальный запуск автотестов:

```bash
pytest -v
```
