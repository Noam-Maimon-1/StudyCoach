# Study Coach — Work Plan

Nov 28, 2026 · @Noam Maimon

## Overview and constraints

A week-by-week plan for building the Study Coach, sized to about **5 hours a week**, with the first exam roughly **5–8 weeks away**.

That gives about 25–30 hours before the exam period, which is enough for a lean MVP and not for the full plan. The plan therefore splits in two:

- **Before the exams (Phases 0–3):** a tool I can actually study with for one course: grounded tutor, past-exam analysis, examiner and mock exam.
- **After the exams (Phases 4–5):** mastery model, calendar scheduling, cross-course strategist, React UI, dashboard link and deployment.

**Scope decisions that follow from the time budget**

- One course only until after the exams.
- A minimal UI (Streamlit) for the MVP; React moves to Phase 5. This differs from the planning doc, and it is deliberate: every hour before the exam should go to features I use.
- Closed questions first; open-answer grading only where an official solution exists.
- No calendar writes before the exams. The examiner tells me what to practise; the automatic plan comes in Phase 4.
- One week in early December is a buffer (travel).

## Timeline

&#91;embedded content: Planned dates · week of Nov 30, 2026 to mid-April 2027\]

Phases 0–3 fit into six working weeks plus one buffer, so the MVP is ready around January 10 and I study with it through the exam period. Phases 4–5 run from February to mid-April. If the first exam is earlier than mid-January, the cut list below says what to drop.

## Weekly rhythm

Five hours works best as two fixed sessions, not scattered half-hours.

- **Session A (\~2.5 h):** build the week's main task.
- **Session B (\~2.5 h):** finish it, write one test or eval case, commit, and update this doc's checkboxes.
- **End of each week:** one working thing on `main`, even if small. A week that ends half-done is the signal to cut scope, not to add hours.
- **Before each session:** five minutes reading the relevant section of the glossary doc, not a full course.

## Phase 0: Setup (week of Nov 30, \~5 h)

**Goal:** a running skeleton and proof that the core LLM call works on my real material.

- [ ] Pick the first course (most past exams, nearest exam) and collect its files: slides, 3+ past exams with solutions, syllabus, and the textbook or required reading if there is one · 0.5 h
- [x] Create the `study-coach` repo on the personal GitHub, with README stub, `.gitignore`, `.env.example` · 0.5 h
- [x] `docker-compose.yml` with Postgres + pgvector; confirm the `vector` extension loads · 1 h
- [x] Python project (uv or poetry), FastAPI "hello" endpoint, SQLAlchemy connection · 1 h
- [ ] Choose the LLM provider, get an API key, set a monthly spending limit · 0.5 h
- [ ] **Spike:** a script that sends one past-exam question to the LLM and gets back a Pydantic object (`topic`, `type`, `points`) · 1.5 h

**Done when:** `docker compose up` starts everything, and the spike classifies 5 real questions sensibly.

## Phase 1: Knowledge base and tutor (Dec 14–27, \~10 h)

**Goal:** ask a question about the course and get a lecturer-style explanation anchored in my material, with each part labelled by source.

**1a · Ingestion (week of Dec 14)**

- [ ] Extract text from PDFs with PyMuPDF, keeping file name and page per block · 1.5 h
- [ ] Chunk by slide or heading; store `chunks` rows with source and page · 1.5 h
- [ ] Generate embeddings and write them to pgvector; add the HNSW index · 1 h
- [ ] CLI command `ingest <course> <folder>` that runs it end to end · 1 h

**1b · Tutor (week of Dec 21)**

- [ ] Retrieval: embed the question, fetch the top chunks by cosine similarity · 1 h
- [ ] Tutor prompt: the chunks set scope, definitions and notation; expand like a lecturer (intuition, formal definition, proof, worked example, common mistakes, exam link); label each part course, textbook or expansion; flag conflicts with the lecturer · 2 h
- [ ] Minimal Streamlit page: course picker, question box, answer with source labels · 1 h
- [ ] Write 10 topic questions; check by hand that each explanation is correct, matches the course's definitions and notation, and cites course parts correctly · 1 h

**Done when:** at least 8 of the 10 test questions get a correct, course-consistent explanation that goes beyond the slides, with course parts correctly cited.

**Deferred:** hybrid search, reranking, OCR, topic map approval UI, web search in trusted sources.

## Phase 2: Exam analysis (week of Dec 28, \~5 h)

**Goal:** know which topics the lecturer actually asks about, and how.

- [ ] Draft the topic list from the syllabus with the LLM; correct it by hand (no UI yet, a YAML file is fine) · 1 h
- [ ] Split each past exam into questions, with points and the matching solution · 1.5 h
- [ ] Classify every question (topic, type) with the Phase 0 spike, now against the fixed topic list; store `exam_questions` · 1 h
- [ ] Hand-label 30 questions and measure classification accuracy: the first eval · 1 h
- [ ] Heat-map view in Streamlit: topics by frequency and average points, with the number of exams behind each · 0.5 h

**Done when:** accuracy is measured and written down, and the heat map matches my own sense of the course.

## Phase 3: Examiner, then study with it (Jan 4–31)

**Goal:** practise in the lecturer's style on the topics that matter most, and use the tool for real during the exam period.

**Build (week of Jan 4, \~5 h)**

- [ ] Examiner: pick topics weighted by heat map × how often I got them wrong; serve real past questions first, generated ones in the same style second · 1.5 h
- [ ] Grading: multiple choice in code; open answers graded by the LLM against the official solution, with a confidence flag · 1.5 h
- [ ] Store `attempts`; a simple per-topic score (share correct over the last N answers) as the first mastery signal · 1 h
- [ ] Mock exam mode: a timed exam drawn from the heat map, with a gap report by topic at the end · 1 h

**MVP ready (Jan 10):** tutor, heat map, examiner and mock exam work for one course.

**Use (Jan 11–31, no fixed build hours)**

- [ ] Study with it daily; keep a short log of what helped and what annoyed me
- [ ] Fix only what blocks studying; everything else goes to the backlog
- [ ] After the exam, note the grade and which topics the coach got right

**Done when:** I practised for the exam with it, and the log has enough notes to plan Phase 4.

## Phase 4: Mastery and calendar (Feb 1 – Mar 7, \~25 h)

**Goal:** the coach decides what to study and puts it on my calendar.

- [ ] Mastery model in code: weighted moving average with difficulty weighting and decay; unit tests · 4 h
- [ ] Spaced repetition: SM-2 first (`next_review` per topic); unit tests · 3 h
- [ ] Diagnostic quiz for a new course (cold start) · 2 h
- [ ] Google Calendar via OAuth: read free slots within my study hours · 3 h
- [ ] Scheduler: greedy placement by priority (frequency × (1 − mastery) × urgency), mixing learning and review, last days reserved for mocks; unit tests (no overlaps, all before the exam) · 5 h
- [ ] Approval screen; only approved blocks are written to the calendar · 3 h
- [ ] Move the agent onto LangGraph: tutor, examiner, mock and planner as nodes, with an approval interrupt · 3 h
- [ ] Langfuse tracing on every LLM call · 1 h
- [ ] Add hybrid search if the Phase 1 test set showed retrieval misses · 1 h

**Done when:** an approved week of study blocks appears on Google Calendar, and the mastery and scheduler tests pass.

## Phase 5: Strategist and polish (Mar 8 – Apr 18, \~30 h)

**Goal:** cross-course strategy, a real UI, and a portfolio-ready repo.

**Strategist**

- [ ] Add a second course through the existing pipeline · 2 h
- [ ] `course_profiles`: LLM proposes format, learning type and difficulty; I approve · 3 h
- [ ] Weekly hour allocation by marginal return, with a timing strategy per course (steady, or light spaced review plus a pre-exam push) and a short explanation · 5 h
- [ ] Strategic alerts: clashing exams, over-investment in a mastered course · 2 h

**Polish**

- [ ] React (Next.js) UI replacing Streamlit: today's plan, practice, heat map, mastery · 8 h
- [ ] Remaining evals: correctness and course consistency, and grading accuracy, all three running in GitHub Actions with thresholds · 4 h
- [ ] MCP server with `get_study_plan`, `get_weak_topics`, `get_upcoming_exams` · 2 h
- [ ] Deploy to Render with a demo on an open course (not BGU material) · 2 h
- [ ] README: architecture diagram, GIF of a practice session, eval table, how to run · 2 h

**Done when:** a public demo runs, the README shows real eval numbers, and the CV line can be written with them.

## If I fall behind

Cut in this order, so the tool still helps before the exam:

1. **Generated questions:** keep only real past-exam questions in the examiner.
2. **Open-answer grading:** multiple choice and self-grading against the official solution only.
3. **Mock exam mode:** practise topic by topic instead.
4. **Streamlit UI:** run the tutor and examiner from the command line.
5. **The classification eval:** label fewer questions (15), but keep the number.

Never cut: source labels in the tutor, and the heat map. They are what make the coach trustworthy and grade-focused.

If the first exam turns out to be before January 10, stop building after Phase 2 and study with the tutor and the heat map.

## Tracking progress

- **This doc:** tick the checkboxes at the end of each session B. The hour estimates are guesses; note the real time next to a task when it runs over, to calibrate later weeks.
- **Git:** one commit per finished task, with the task's wording as the message, so the history doubles as the changelog.
- **Eval log:** a short `evals/RESULTS.md` with date, change and score, for every eval run. This becomes the README's eval table.
- **Weekly check:** on Saturday, compare done vs. planned. Two weeks in a row behind means applying the cut list, not stretching the timeline.
