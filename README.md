# GIVA — Gwen Land Bot Foundation

A small, testable foundation for a Bale bot named **GIVA** with a game-world namespace called **Gwen Land**.

## Naming
- Bot: **GIVA**
- World: **GWEN LAND**
- Signature: `◈GIVA◈`

## What is included
- Clean command router
- Friendly / playful / serious tone engine
- Welcome messages with anti-repetition
- Abstract Bale adapter boundary
- SQLite storage for users, settings, and audit logs
- Basic security checks and idempotency hooks
- Unit tests

## Important Bale note
The adapter in this starter is intentionally abstract. Current Bale bot/API endpoints and capabilities were not verified from an official public documentation source in this run, so the project does **not** invent endpoints. Fill in `src/giva/adapters/bale_adapter.py` when you have the official Bale integration details.

## Run locally (Android-friendly)
```bash
python -m venv .venv
# activate the environment, then:
pip install -r requirements.txt
python -m giva.main
```

## Run tests
```bash
pytest -q
```

## Suggested GitHub files
- `src/giva/` application package
- `tests/` automated tests
- `assets/giva_profile.png` profile image
- `.env.example` environment template

## First boot
The local demo starts an in-memory SQLite database, creates a sample user, and prints a welcome message. No secret token is included.
