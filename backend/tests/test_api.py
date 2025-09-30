import sys
import os
import json

# Adiciona o diretório da pasta 'app' ao sys.path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'app')))

from fastapi.testclient import TestClient
from app import auth
from app.main import app, STUDIES

client = TestClient(app)

def test_health():
    response = client.get("/health/")
    assert response.status_code == 200
    assert response.json().get("status") == "ok"

def test_create_and_get_study(monkeypatch):
    # Monkeypatch para simular autenticação sem depender de cabeçalhos
    def fake_get_current_user():
        return auth.UserPublic(username="testuser")

    monkeypatch.setattr("main.get_current_user", fake_get_current_user)

    # Criar estudo
    payload = {"title": "Estudo XPTO", "description": "Descrição de teste"}
    response = client.post("/studies/", json=payload)
    assert response.status_code == 201
    data = response.json()
    assert "id" in data
    assert data["title"] == "Estudo XPTO"

    # Obter estudo criado
    study_id = data["id"]
    response_get = client.get(f"/studies/{study_id}")
    assert response_get.status_code == 200
    assert response_get.json()["title"] == "Estudo XPTO"
