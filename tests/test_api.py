import io
from datetime import datetime, timezone
from types import SimpleNamespace
from unittest.mock import AsyncMock, patch
from fastapi.testclient import TestClient
from PIL import Image
from app.core.deps import get_current_active_user
from app.db.session import get_session
from app.main import app

client = TestClient(app)

# заглушка активного пользователя вместо JWT-токена
def fake_user():
    return SimpleNamespace(id=1, is_active=True)

# заглушка асинхронной сессии база данных
def fake_db():
    return AsyncMock()

# имитируем сохранение записи в базу данных
async def fake_save(**kwargs):
    return {**kwargs, "id": 1, "created_at": datetime.now(timezone.utc)}

def test_get_info():
    r = client.get("/info")
    assert r.status_code == 200

def test_delete_history_without_token():
    r = client.delete("/history")
    assert r.status_code == 401

def test_forward_without_file():
    app.dependency_overrides[get_current_active_user] = fake_user
    r = client.post("/forward")
    app.dependency_overrides.clear()
    assert r.status_code == 422

def test_forward_with_image():
    app.dependency_overrides[get_current_active_user] = fake_user
    app.dependency_overrides[get_session] = fake_db

    buf = io.BytesIO()
    Image.new("RGB", (64, 64)).save(buf, format="JPEG")
    buf.seek(0)

    with patch("app.api.forward.create_prediction", new=fake_save): # patch временно подменяет
        r = client.post("/forward", files={"image": ("scan.jpg", buf, "image/jpeg")})

    app.dependency_overrides.clear()
    assert r.status_code == 201
    assert r.json()["predicted_class"] in {"CNV", "DME", "DRUSEN", "NORMAL"}






