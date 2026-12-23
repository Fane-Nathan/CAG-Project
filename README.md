# CAG-Project

Ask a question about a web page. The service crawls the page, asks Gemini, and keeps both the page and the answer in Redis, so asking again needs no new crawl and no new model call.

[How it works, with a page to try it from](https://cag-portfolio.vercel.app/)

## What it does

- **Page cache:** a crawled page is kept as Markdown for two hours.
- **Answer cache:** the same question about the same page is answered from Redis for an hour. A match must be exact.
- **Chat history:** a request can carry the last five turns of a conversation.

## Set up

You need Python 3.11, Redis and a [Gemini API key](https://aistudio.google.com/apikey).

```bash
git clone https://github.com/Fane-Nathan/CAG-Project.git
cd CAG-Project
pip install -r requirements.txt
crawl4ai-setup            # installs the browser that reads pages
cp .env.example .env      # then put your key in it
docker compose up -d redis
```

## Run

```bash
uvicorn app.main:app --reload   # the API, with its docs at http://localhost:8000/docs
python cli.py                   # a menu for the same calls
```

| Call | What it does |
| --- | --- |
| `POST /cag` | Answers a question about a page |
| `POST /crawl` | Returns a page as Markdown |
| `POST /generate` | Sends a prompt to Gemini, with the answer cache |
| `POST /history/add`, `GET /history/get/{user_id}` | Stores and reads chat turns |
| `GET /health` | Says whether the service is up |

`GEMINI_MODEL` picks another model, and `CORS_ORIGINS` lets other sites call the API from a browser.

**Keep it on your own computer.** The calls under `/admin`, which clear the cache among other things, ask for no sign-in.

## Folders

- `app/`: the FastAPI service described here.
- `src/`: an earlier version, with a separate Redis server in `src/redis_server/`.

## Tests

```bash
pip install -r requirements-dev.txt
pytest tests
```
