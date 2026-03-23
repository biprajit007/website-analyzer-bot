# Website Analyzer Bot

A rule-based website analyzer that fetches a page, extracts metadata, scores simple conditions, and can send a Telegram notification.

## Run
```bash
cp .env.example .env
docker compose up --build
```

POST http://localhost:18100/analyze
