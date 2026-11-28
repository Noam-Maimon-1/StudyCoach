# Study Coach

AI tutor, examiner and study strategist for my university courses.
Personal portfolio project, built at ~5 hours a week.

Full context lives in `docs/`:
- `docs/PLANNING.md` — what the system is and why
- `docs/WORKPLAN.md` — phases, tasks, "done when" criteria
- `docs/DECISIONS.md` — architecture decisions and rejected alternatives

Read the relevant section of WORKPLAN.md before starting a task.

## Stack

- Python 3.12, managed with uv
- FastAPI (API), Streamlit (MVP UI; React comes in Phase 5)
- Postgres + pgvector via docker compose
- SQLAlchemy + Alembic for models and migrations
- Pydantic for every structured LLM output
- PyMuPDF for PDF extraction
- pytest for tests

## Commands

```bash
docker compose up -d                       # Postgres + pgvector
uv run pytest                              # all tests
uv sync                                    # install dependencies
uv run uvicorn study_coach.main:app --reload  # API
uv run python -m study_coach.ingest <course> <folder>  # ingest course files
uv run python -m evals.classification      # question-classification eval
uv run streamlit run ui/app.py             # MVP UI
```

## Repo layout

Application code is one installable package under `src/study_coach/`
(src layout); import it as `study_coach.<module>`.

```
src/study_coach/
  config.py    settings from .env (pydantic-settings)
  db.py        SQLAlchemy engine and sessions
  main.py      FastAPI app
  ingest/      PDF extraction, chunking, embeddings
  analysis/    exam splitting, question classification, heat map
  mastery/     mastery model and spaced repetition
  planner/     per-course priorities and scheduling
  strategist/  course profiles, cross-course allocation (Phase 5)
  agent/       tutor, examiner, mock exam (LangGraph from Phase 4)
  models/      SQLAlchemy models
migrations/  Alembic migrations
ui/          Streamlit
evals/       labelled sets, eval scripts, RESULTS.md
tests/
docs/
data/        course material — gitignored, never committed
```

## Rules

- **Deterministic core.** Mastery, spaced repetition, scheduling and hour
  allocation are plain Python with unit tests. The LLM explains and
  classifies; it never makes these decisions.
- **Structured outputs.** Every LLM output that gets stored goes through a
  Pydantic model. Validate, don't parse free text.
- **Tutor answers.** The course material sets scope, definitions and
  notation. Explanations may expand beyond the slides, but every part is
  labelled `course` (with file and page), `textbook` (with page) or
  `expansion`. Conflicts with the lecturer's version are flagged.
- **Secrets and data.** Never commit `.env`, API keys, or anything under
  `data/`. Use `.env.example` for new settings.
- **Small steps.** One task per session. Small commits; the commit message
  is the task's wording from WORKPLAN.md.
- **Evals.** When a change touches a prompt or a model choice, run the
  relevant eval and append the result to `evals/RESULTS.md`.
- **Architecture.** Don't introduce new frameworks, services or major
  dependencies without asking. Decisions are made outside this session and
  recorded in `docs/DECISIONS.md`.

## How I want to work

- Start non-trivial tasks with a short plan and wait for my approval.
- I need to defend this code in interviews. After finishing a task,
  summarise what changed and why, and point out anything non-obvious.
- When I ask, quiz me with two questions about the code you wrote.
- I write the mastery model, the scheduler and the evals myself. For
  those, review my code and write tests; don't write the implementation
  unless I ask.
