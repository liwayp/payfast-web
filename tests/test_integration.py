"""Integration tests: need a real PostgreSQL (DB_HOST, DB_PORT, DB_PASSWORD)."""

import pytest

pytestmark = pytest.mark.integration


def test_health_reports_db_up(client):
    resp = client.get("/health")
    assert resp.status_code == 200
    assert resp.get_json() == {"status": "ok", "db": "up"}


def test_payment_is_stored_and_listed(client):
    resp = client.post("/payments", json={"amount": 150000})
    assert resp.status_code == 201
    new_id = resp.get_json()["id"]

    listed = client.get("/payments").get_json()
    assert any(p["id"] == new_id and p["amount"] == 150000 for p in listed)
