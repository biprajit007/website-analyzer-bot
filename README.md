# website-analyzer-bot

A FastAPI service that fetches a URL, extracts a page title, meta description, and a sample of links, computes a simple health score, and can optionally send the result to Telegram.

## Key features

- HTTP analysis endpoint
- HTML parsing with BeautifulSoup
- Optional Telegram notification
- Dockerized deployment

## Project structure

- `app.py` — Analysis and Telegram logic
- `.env.example` — Telegram configuration
- `Dockerfile` — Container image build
- `docker-compose.yml` — Local deployment

## Requirements

- Docker and Docker Compose, or Python 3.11 with dependencies installed
- Outbound network access to analyzed websites

## Setup

```bash
git clone https://github.com/biprajit007/website-analyzer-bot.git
cd website-analyzer-bot
cp .env.example .env
docker compose up --build
```

## Usage

### Analyze a page

```bash
curl -X POST http://localhost:18100/analyze -H 'Content-Type: application/json' -d '{"url":"https://example.com","notify":false}'
```

### Analyze and notify

```bash
curl -X POST http://localhost:18100/analyze -H 'Content-Type: application/json' -d '{"url":"https://example.com","notify":true}'
```

## Sample output

```text
{"url":"https://example.com","status_code":200,"title":"Example Domain","meta_description":"...","link_count_sampled":1,"sample_links":["https://www.iana.org/domains/example"],"score":2,"decision":"healthy"}
```

## Limitations / next improvements

- Scoring is intentionally simplistic
- Only samples the first 20 links
- No crawling beyond the requested page
