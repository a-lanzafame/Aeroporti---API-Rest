import pytest
from fastapi.testclient import TestClient
import database
import crud
from main import app, CHIAVE

client = TestClient(app)

@pytest.fixture(autouse=True)
def pulisci_db():
    lista_pulita = [
        {"id": 1, "codice": "MXP", "città": "Milano"},
        {"id": 2, "codice": "BGY", "città": "Bergamo"}
    ]
    database.db_aeroporti = lista_pulita
    crud.db_aeroporti = lista_pulita

def test_ottieni_tutti():
    response = client.get("/aeroporti?page=1&size=2")
    assert response.status_code == 200
    json_data = response.json()
    assert "page" in json_data
    assert "data" in json_data

def test_ottieni_singolo_successo():
    response = client.get("/aeroporti/1")
    assert response.status_code == 200

def test_ottieni_singolo_non_trovato():
    response = client.get("/aeroporti/999")
    assert response.status_code == 404

def test_crea_aeroporto_senza_chiave():
    nuovo = {"codice": "FCO", "città": "Roma"}
    response = client.post("/aeroporti", json=nuovo)
    assert response.status_code == 401

def test_crea_aeroporto_successo():
    nuovo = {"codice": "FCO", "città": "Roma"}
    headers = {"X-API-KEY": CHIAVE}
    response = client.post("/aeroporti", json=nuovo, headers=headers)
    assert response.status_code == 201

def test_elimina_aeroporto_successo():
    headers = {"X-API-KEY": CHIAVE}
    response = client.delete("/aeroporti/1", headers=headers)
    assert response.status_code == 200