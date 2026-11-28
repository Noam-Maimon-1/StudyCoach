# Study Coach

An AI tutor, examiner and study strategist for my university courses.

It tells me what to study, teaches like a lecturer (anchored in the course
material, with every claim cited to a slide, page or textbook), drills me in
the style of each lecturer's past exams, and plans study time around my exams.

**What sets it apart from chat-over-documents tools:** past-exam analysis,
per-topic mastery tracked over time, cross-course strategy, and a study plan
wired into my calendar.

> Status: early development (Phase 0 — setup). See [docs/WORKPLAN.md](docs/WORKPLAN.md).

## Design principles

- **Deterministic core.** Mastery, spaced repetition, scheduling and hour
  allocation are plain, unit-tested Python. The LLM explains and classifies;
  it never makes these decisions.
- **Structured outputs.** Every stored LLM output is validated through a
  Pydantic model.
- **Grounded answers.** Each part of a tutor explanation is labelled as
  `course` (file and page), `textbook` (page) or `expansion`.

## Stack

Python 3.12 (uv) · FastAPI · Streamlit (MVP UI) · Postgres + pgvector ·
SQLAlchemy + Alembic · Pydantic · PyMuPDF · pytest

## Getting started

```bash
docker compose up -d                       # Postgres + pgvector
uv run pytest                              # tests
uv run python -m ingest <course> <folder>  # ingest course files
uv run streamlit run ui/app.py             # MVP UI
```

## Local database

Postgres 16 with the pgvector extension runs in Docker. It stores both the
relational data and the embeddings.

```bash
cp .env.example .env        # first time only; set a real POSTGRES_PASSWORD
docker compose up -d        # start; wait until `docker compose ps` shows "healthy"
docker compose down         # stop (data is kept in the pgdata volume)
docker compose down -v      # stop and delete all data
```

Verify that pgvector works (use your `POSTGRES_USER` / `POSTGRES_DB` if you
changed them):

```bash
docker compose exec db psql -U studycoach -d studycoach \
  -c "CREATE EXTENSION IF NOT EXISTS vector;" \
  -c "SELECT '[1,2,3]'::vector;"
```

The last query should print `[1,2,3]`.

## Backend

Requires [uv](https://docs.astral.sh/uv/) and Python 3.12. Start the local
database first (see above); the app reads its settings from `.env`.

```bash
uv sync                                              # create .venv and install dependencies
uv run uvicorn study_coach.main:app --reload         # API on http://localhost:8000
uv run pytest                                        # tests
```

Check it: `GET /hello` returns `{"message": "hello"}`, and `GET /health/db`
returns `{"db": "ok", "pgvector": true}` while the database is up.
Interactive API docs are at http://localhost:8000/docs.

## Docs

- [Planning](docs/PLANNING.md) — what the system is and why
- [Work plan](docs/WORKPLAN.md) — phases, tasks and "done when" criteria
- [Decisions](docs/DECISIONS.md) — architecture decisions and rejected alternatives
