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

## Docs

- [Planning](docs/PLANNING.md) — what the system is and why
- [Work plan](docs/WORKPLAN.md) — phases, tasks and "done when" criteria
- [Decisions](docs/DECISIONS.md) — architecture decisions and rejected alternatives
