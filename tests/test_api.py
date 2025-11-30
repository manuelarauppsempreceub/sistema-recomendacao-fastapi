from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_status():
    resp = client.get("/status")
    assert resp.status_code == 200
    assert resp.json() == {"status": "ok"}


def test_recomendacoes_top():
    resp = client.get("/recomendacoes/top?n=5&min_ratings=20")
    assert resp.status_code == 200
    assert isinstance(resp.json(), list)


def test_recomendacoes_usuario():
    resp = client.get("/recomendacoes/usuario/1?n=5&min_ratings=10")
    assert resp.status_code in (200, 404)  # depende do filtro
