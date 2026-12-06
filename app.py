"""PayFast web: a small payments API (Week 7 starter)."""

import os

import psycopg
from flask import Flask, jsonify, request

VERSION = os.environ.get("APP_VERSION", "2.1.0")

app = Flask(__name__)

_schema_ready = False


def get_conn():
    """Open a new connection to PostgreSQL using the DB_* environment variables."""
    return psycopg.connect(
        host=os.environ.get("DB_HOST", "db"),
        port=int(os.environ.get("DB_PORT", "5432")),
        dbname=os.environ.get("DB_NAME", "payfast"),
        user=os.environ.get("DB_USER", "payfast"),
        password=os.environ.get("DB_PASSWORD", ""),
        connect_timeout=3,
    )


def ensure_schema():
    """Create the payments table on first use."""
    global _schema_ready
    if _schema_ready:
        return
    with get_conn() as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS payments (
                id         SERIAL PRIMARY KEY,
                amount     NUMERIC(14, 2) NOT NULL,
                created_at TIMESTAMPTZ NOT NULL DEFAULT now()
            )
            """
        )
    _schema_ready = True


@app.get("/")
def index():
    return jsonify(service="payfast-web", version=VERSION)


@app.get("/health")
def health():
    try:
        with get_conn() as conn:
            conn.execute("SELECT 1")
    except psycopg.OperationalError:
        return jsonify(status="degraded", db="down"), 503
    return jsonify(status="ok", db="up")


@app.get("/payments")
def list_payments():
    ensure_schema()
    with get_conn() as conn:
        rows = conn.execute(
            "SELECT id, amount, created_at FROM payments ORDER BY id"
        ).fetchall()
    return jsonify(
        [{"id": r[0], "amount": float(r[1]), "created_at": r[2].isoformat()} for r in rows]
    )


@app.post("/payments")
def add_payment():
    amount = request.get_json()["amount"]
    ensure_schema()
    with get_conn() as conn:
        row = conn.execute(
            "INSERT INTO payments (amount) VALUES (%s) RETURNING id", (amount,)
        ).fetchone()
    return jsonify(id=row[0], amount=amount), 201
