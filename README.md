# payfast-web

![ci](https://github.com/liwayp/payfast-web/actions/workflows/ci.yml/badge.svg)

PayFast payments API: Flask + PostgreSQL. Week 7 (Unit 4 · DevOps): GitHub Actions and the CI pipeline.

## Endpoints

| Method | Path        | What it does                         |
|--------|-------------|--------------------------------------|
| GET    | `/`         | service name and version             |
| GET    | `/health`   | `{"status": "ok", "db": "up"}`       |
| GET    | `/payments` | list stored payments                 |
| POST   | `/payments` | store a payment: `{"amount": 150000}` |

## Run locally

```bash
cp .env.example .env            # then put a real password in .env
docker compose up -d --build
curl localhost:8000/health
```

## Tests

```bash
python3 -m venv .venv && . .venv/bin/activate
pip install -r requirements.txt -r requirements-dev.txt
pytest -m "not integration"     # unit tests, no database
pytest -m integration           # needs PostgreSQL: DB_HOST, DB_PORT, DB_PASSWORD
```

CI: GitHub Actions runs `hello` on push, on pull requests, by hand and every weekday at 06:17 UTC.

Steps with `if:` run only when their condition is true (PF-705).
