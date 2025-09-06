# tests/test_sentiment.py
import pytest
from backend.app import app  # Asegúrate de que app esté importable desde aquí

@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client

def test_sentimiento_positivo_modelo(client):
    response = client.post("/api/sentiment", json={"text": "Me encantó el servicio"})
    data = response.get_json()
    assert response.status_code == 200
    assert data["label"] == "positivo"
    assert "score" in data
    assert "ajustado" in data

def test_sentimiento_negativo_por_regla(client):
    response = client.post("/api/sentiment", json={"text": "El lugar estaba sucio y fue pésimo"})
    data = response.get_json()
    assert response.status_code == 200
    assert data["label"] == "negativo"
    assert data["ajustado"] is True

def test_texto_vacio(client):
    response = client.post("/api/sentiment", json={"text": ""})
    data = response.get_json()
    assert response.status_code == 400
    assert "error" in data