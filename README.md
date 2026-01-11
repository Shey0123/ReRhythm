# Re:Rhythm

## Setup

1. Copy env file:

```bash
cp .env.example .env
```

2. Build and run:

```bash
docker compose up --build
```

## Verify

- http://localhost:8000/health
- http://localhost:8000/

## Database

- SQLite database file: `app.db`
- Stored on the mounted volume, so it persists across container restarts
