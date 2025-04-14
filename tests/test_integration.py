from fastapi.testclient import TestClient
import pytest
from app.main import app
from app.db import Base, engine, SessionLocal

Base.metadata.drop_all(bind=engine)
Base.metadata.create_all(bind=engine)

client = TestClient(app)


def test_post_wallet_info(monkeypatch):
    def fake_get_wallet_info(wallet_address: str) -> dict:
        return {"trx_balance": 100.0, "bandwidth": 500.0, "energy": 300.0}

    monkeypatch.setattr("app.tron_client.get_wallet_info", fake_get_wallet_info)

    response = client.post("/wallet_info", json={"wallet_address": "TFAKEADDRESS"})
    assert response.status_code == 200
    data = response.json()
    assert data["wallet_address"] == "TFAKEADDRESS"
    assert data["trx_balance"] == 100.0
    assert data["bandwidth"] == 500.0
    assert data["energy"] == 300.0


def test_get_wallet_requests():
    response_post = client.post("/wallet_info", json={"wallet_address": "TFAKEADDRESS2"})
    assert response_post.status_code == 200

    response = client.get("/wallet_requests?skip=0&limit=10")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert len(data) >= 1
