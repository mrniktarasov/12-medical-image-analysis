# Вклад участников команды

## 1. Никита Тарасов — инфраструктура, Docker, конфиг, документация

- Структура проекта `app/` (`api`, `schemas`, `services`, `db`, `core`) и обновление `pyproject.toml` (fastapi, uvicorn, sqlalchemy, alembic, pydantic-settings, python-jose, passlib, pillow, torch/torchvision).
- `Dockerfile` (multi-stage, non-root `USER med_user`), `docker-compose.yml` (app + postgres), `.dockerignore`.
- `.env.example` и `app/core/config.py` на Pydantic Settings.
- Документация: запуск через `docker compose up`, открытие `/docs`, примеры `curl` (включая загрузку изображения на `/forward`).
- Базовые эндпоинты `GET /info` и `GET /health`.

## 2. Юлия Захарова — база данных и слой данных

- SQLAlchemy-модели: `User`, `PredictionHistory` (`id`, `user_id`, `filename`, `predicted_class`, `confidence`, `created_at`, `model_version` и др.).
- Настройка Alembic и первая миграция (без `create_all`).
- Сессия базы данных через `Depends`.
- CRUD: создание записи истории, получение с фильтрами и пагинацией, удаление.
- Связка слоя данных с роутами после появления схем.

## 3. Виталий Санин — авторизация, схемы и каркас API

- JWT: создание токена, зависимости `get_current_user` / `get_current_active_user` через `Depends`.
- Эндпоинты `/auth/login` и `/auth/register`.
- Pydantic-схемы запросов и ответов (`/forward`, `/history`, `/info`, ошибки и т.д.).
- Каркас роутеров (`APIRouter`) и корректные HTTP-коды (201/400/401/403/404/422).
- Защита роутов через `Depends` на JWT там, где это требуется.

## 4. Василий Дроздов — инференс модели, основные эндпоинты, тесты

- Сервис загрузки модели (ResNet50 из чекпоинта) и препроцессинг изображения.
- `POST /forward`: `multipart/form-data` → предсказание и сохранение в историю.
- `GET /history` с пагинацией и фильтрацией (`limit`, `offset`, `class_name`, `from_date` и т.д.).
- Защищённый `DELETE /history` или `DELETE /history/{id}` (нужен JWT).
- Базовые тесты `pytest` + `TestClient`:
  - `GET /info` → 200
  - невалидный запрос → 422
  - доступ без JWT → 401
  - успешный `/forward` и запись в историю (мок модели или тестовое изображение)
