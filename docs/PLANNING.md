# Study Coach — Planning Doc

Nov 27, 2026 · @Noam Maimon

## Goal

A personal coach whose single goal is for me to finish the semester with high grades. It tells me what to study, teaches like a university lecturer, anchored in the course but not limited to the slides, drills me in the style of each lecturer's exams, plans study time on my calendar, and acts as a sharp strategist across all my courses.

**What sets it apart from chat-over-documents** (Claude Projects, NotebookLM): past-exam analysis, per-topic mastery tracked over time, cross-course strategy, and a study plan wired into my calendar.

**Success metrics**

- Exam grades in the courses where I used it.
- Fewer weak topics over the semester, per the mastery model.
- Portfolio numbers: topic-classification accuracy for exam questions, and auto-grading accuracy against official solutions.

## Scope

The MVP targets one course and the upcoming exam period. Cross-course strategy and the dashboard link come once there are at least two courses to balance.

|  | MVP | Later |
| --- | --- | --- |
| **Courses** | One course with past exams | Every course this semester |
| **Material** | PDFs and slides I upload | Lecture summaries from LectureFlow, pull from Moodle |
| **Teaching and practice** | Lecturer-style explanations anchored in the course, closed questions, mock exam | Open-ended and calculation questions with full grading |
| **Planning** | Plan up to the exam, approved before it touches the calendar | Strategist: time allocation and timing across courses |
| **Interface** | Simple web app | Link to the personal dashboard over MCP |

**Out of scope:** doing graded assignments for me. The coach teaches and drills; I write the assignments.

## How it works

Three inputs feed the system, and the planner decides what to study today. The core is the loop: practice → mastery → re-plan.

&#91;embedded content: Coach flow · practice and mastery loop\]

The tutor retrieves from the knowledge base, the examiner updates the mastery model, and nothing reaches the calendar without my approval.

## Ingestion

I upload files per course and the coach processes them once. Every chunk keeps its source, so any explanation can cite a slide or a page.

| Type | Example | Processing |
| --- | --- | --- |
| Course material | Slides, textbook, notes | Text extraction, chunking, embeddings, topic tagging |
| Past exams | PDF of an exam and its solution | Split into questions, tag each with topic and type, link to solution |
| Schedules | Syllabus, exam dates | Extract dates and grade weights; dates also from the Moodle iCal |

**Processing steps**

1. **Text extraction:** a PDF library for digital material, OCR for scanned exams.
2. **Chunking:** by headings and slides rather than a fixed character count, to keep context intact.
3. **Topic map:** the LLM proposes topics and subtopics from the syllabus and material; I approve or fix them. This is the only manual step, and it improves everything downstream.
4. **Tagging and indexing:** every chunk and every exam question gets a topic and is stored with an embedding.

## Past-exam analysis

This is what makes the coach grade-focused: it knows not only what is in the material, but what the lecturer actually asks.

**Stored for every question:**

- Topic and subtopic
- Type: definition, proof, calculation, code, case analysis, multiple choice
- Points, and the year or sitting
- Link to the official solution, if one exists

**What comes out of it:**

- **Topic heat map:** how often each topic appears and its average weight.
- **Style profile:** which question types the lecturer favours; the examiner imitates it.
- **Trends:** topics rising or fading in recent years.

Classification uses the LLM with structured output (Pydantic). With few past exams the map is less reliable, so the coach shows how many exams stand behind every number.

## Mastery model and spaced repetition

Every topic has a mastery score between 0 and 1. It is computed in code, not by the LLM, so it stays predictable and testable.

- **Update:** every practice answer updates the score. Correct answers raise it, wrong ones lower it, and harder questions count more. Start with a weighted moving average; upgrade later to Elo or BKT.
- **Decay:** a score that has not been practised for a while drifts down, because forgetting is real.
- **Spaced repetition:** a topic answered correctly comes back after a growing interval; a failed topic comes back soon. An SM-2 or FSRS-style algorithm.
- **Cold start:** a short diagnostic quiz when a course is added, so mastery does not start at zero.

## Coach modes

One agent with several modes. Each mode is a node in a LangGraph graph with its own prompt and tools.

| Mode | What happens | Tools |
| --- | --- | --- |
| **Tutor** | Explains like a lecturer: the course sets scope and notation, then it expands with intuition, proofs and worked examples, labelling each part by source; I can ask for "simpler" or "an example" | Knowledge-base search |
| **Socratic guide** | Leading questions instead of the answer, so I reach the solution myself | Knowledge base, mastery model |
| **Examiner** | Questions in the lecturer's style on my weak topics, graded with feedback | Past exams, mastery model |
| **Mock exam** | A full timed exam drawn from the heat map, with a gap report at the end | Past exams, exam analysis |
| **Planner** | "What should I study today?" and a plan up to the exam | Mastery model, calendar |
| **Strategist** | Weekly and semester-level allocation across courses (see below) | Course profiles, all planners, calendar |

**Grading:** multiple-choice answers are graded in code. For open answers the LLM grades against the official solution or a rubric and flags when it is unsure, so grading stays transparent and I can appeal.

## Tutor: anchored in the course, expanded like a lecturer

Slides are often a skeleton. The tutor fills it in the way a good lecturer would, without drifting from what the exam will expect.

| Layer | Source | Role |
| --- | --- | --- |
| **Course anchor** | Slides, syllabus, past exams | Decides **what** to teach: scope, definitions, notation, what the lecturer asks |
| **Expansion** | The model's general knowledge, the course textbook, trusted outside sources | Decides **how** to teach: intuition, detail, examples, proofs the slides skipped |

**Rule:** expansion is free, but definitions, notation and scope come from the course. When the textbook or general convention differs from the lecturer, the tutor says so and explains what to write in the exam.

**Shape of an explanation**

1. **Intuition:** why the concept exists and what problem it solves.
2. **Formal definition** in the course's notation.
3. **Detail:** the proof or reasoning, even where the slide has one line.
4. **Worked example,** ideally in the style of past exam questions.
5. **Common mistakes** and traps.
6. **Exam link:** how often the topic appeared and in what form.

**Source labels:** every part of an explanation is marked as **course** (with slide or page), **textbook** (with page) or **expansion** (the model's general knowledge). I always know what is "what the lecturer said" and what to double-check.

**Later, optional:** web search restricted to trusted sources (open textbooks, university open courseware), with citations.

## Study plan on the calendar

Scheduling is a deterministic algorithm; the LLM only explains the decisions in plain language.

**Topic priority** = frequency in exams × (1 − mastery) × urgency from days to the exam.

1. **Available time:** free slots from Google Calendar, within my study hours and a daily maximum.
2. **Scheduling:** 45–90 minute blocks by priority, mixing new learning with spaced review.
3. **Before the exam:** the last days are reserved for mock exams and weak-topic review.
4. **Approval:** the proposal is shown to me; only approved blocks are written to the calendar.
5. **Adapting:** every evening the plan updates from what got done and from changes in mastery.

## Strategist: cross-course priorities

A layer above the per-course coaches that thinks like a sharp personal advisor: where my hours earn the most grade points, when each course should be studied, and what is about to go wrong.

**What it does**

1. **Profiles every course** by its characteristics rather than by gut feeling.
2. **Allocates weekly hours across courses.**
3. **Picks a timing strategy per course:** steady practice through the semester, or a concentrated push before the exam.
4. **Raises strategic alerts:** "two exams two days apart, start the second one now", or "you're over-investing in a course you already master".

**Course profile**

| Attribute | Source |
| --- | --- |
| **Exam format:** multiple choice, open, calculation, code | Past-exam analysis (automatic) |
| **Learning type:** memorisation, or understanding and practice | Question types in past exams, syllabus |
| **Difficulty for me** | Mastery model for the course |
| **Weight:** credits, assignments, protective grade | Syllabus, or me |
| **My target:** a target grade, or "just pass" | Me |
| **Exam date and its neighbours** | Moodle iCal, calendar |

The LLM proposes each profile; I approve or correct it. The decisions themselves are made in code.

**Allocation logic:** the key question is how many grade points one more hour buys in each course. An hour in a course I already master is worth less than an hour in a weak, high-credit course that needs practice over time. The strategist distributes hours by that marginal return (greedy first, OR-Tools later) and explains the split in words.

**Memorisation courses:** a recall-only multiple-choice course needs far fewer hours during the semester, so most time goes to courses that need understanding and practice. Research on learning, however, consistently finds that memorised material is retained better with spaced review than with cramming, which works short-term but is riskier. The default strategy for such a course is therefore short flashcard sessions (10–15 minutes, a few times a week) plus a concentrated block before the exam. I can override the default per course, and the strategist respects my choice.

**Implementation:** a Strategist node in LangGraph with weekly and semester-level planning, a `course_profiles` table, and a simple allocation optimiser. It arrives in phase 5, since balancing needs at least two courses.

## Tech stack

The same stack as the personal dashboard, so linking the two is simple and the tooling stays consistent.

| Layer | Choice | Why |
| --- | --- | --- |
| LLM | Claude via the Anthropic API | Explanations, classification, grading, structured output |
| Orchestration | LangGraph | Modes (tutor, examiner, planner, strategist) and approval stops |
| PDF extraction | PyMuPDF, plus OCR (Tesseract) for scans | Material and exams |
| Embeddings and search | pgvector on Postgres | RAG with source citations |
| Structured output | Pydantic | Question classification, graded answers |
| Mastery and review | Python code (moving average, SM-2 or FSRS) | Deterministic and testable |
| Scheduling and allocation | Greedy algorithm, later OR-Tools | Study plan, cross-course hours |
| API and UI | FastAPI + React (Next.js) | Study and practice interface |
| Observability | Langfuse | Tracing and cost |
| Deployment | Docker, Render, GitHub Actions | Same as the dashboard |

## Repo layout and DB schema

```
study-coach/
├── ingest/            # PDF extraction, OCR, chunking, embeddings
├── analysis/          # exam splitting, question classification, heat map
├── mastery/           # mastery model and spaced repetition
├── planner/           # per-course priorities and calendar scheduling
├── strategist/        # course profiles and cross-course allocation
├── agent/             # LangGraph graph: tutor, guide, examiner, mock exam
│   └── prompts/
├── mcp_server/        # get_study_plan, get_weak_topics for the dashboard
├── api/               # FastAPI
├── web/               # React / Next.js
├── db/                # models and migrations
├── evals/             # labelled sets and measurement scripts
├── tests/
├── docker-compose.yml
└── README.md
```

| Table | Key fields |
| --- | --- |
| `courses` | id, name, exam\_date, grade\_weights |
| `course_profiles` | course\_id, exam\_format, learning\_type (memorisation / understanding), difficulty, credits, target\_grade, timing\_strategy (steady / spaced\_light\_then\_push) |
| `topics` | id, course\_id, parent\_id, name, approved |
| `chunks` | id, course\_id, topic\_id, source\_file, page, text, embedding |
| `exam_questions` | id, course\_id, exam\_label, topic\_id, type, points, text, solution |
| `attempts` | id, question\_id, answer, correct, score, graded\_by (code / llm), confidence, answered\_at |
| `mastery` | topic\_id, score, last\_practiced, next\_review |
| `study_blocks` | id, course\_id, topic\_id, start, duration\_min, kind (learn / review / mock), status, calendar\_event\_id |

## Evals and quality

Three evals, each yielding a number worth showing. All run in CI on every prompt or model change.

| Eval | How it is measured | Why it matters |
| --- | --- | --- |
| **Question-to-topic classification** | Hand-label past-exam questions, measure accuracy against the model | The heat map and all planning depend on it |
| **Correctness and course consistency** | A set of topic questions: is the explanation correct, expansions included; do definitions and notation match the course; do course-labelled parts cite the right place? | A wrong explanation can cost points |
| **Grading accuracy** | Answers I graded myself vs. the model's grading | Trust in the examiner and the mock exam |

Plus unit tests for the deterministic code (mastery updates, spaced repetition, scheduling with no overlaps and before the exam, hour allocation), and Langfuse to trace every run and its cost.

## Roadmap

The order follows the exam period: first what helps me study, then automatic planning, then cross-course strategy.

&#91;embedded content: Roadmap · 5 phases, each with a gate\]

By the end of phase 3 there is a tool I can study with for an exam; phases 4–5 turn it into a full coach and strategist.

## Risks and open decisions

| Risk | Impact | Mitigation |
| --- | --- | --- |
| Wrong explanation from the model | I learn something incorrect | Every part labelled course, textbook or expansion; definitions and notation follow the course; conflicts with the lecturer are flagged; correctness eval; self-check on math |
| Wrong grading on open questions | False confidence or frustration | Grade against the official solution, flag uncertainty, allow appeals |
| Few past exams | Unreliable heat map | Show how many exams stand behind every number |
| Low-quality scanned exams | Missing questions | OCR plus a quick manual check after splitting |
| Wrong course profile | Hours go to the wrong course | Profiles are proposals I approve; allocation is explained in words |
| Building eats into studying | The project hurts its own goal | Narrow MVP: one course, real use from phase 3 |
| Rights to course material | Publishing problems | Public repo and demo use sample material, not course content |

**Open decisions**

- [x] Which course first (ideally the one with the most past exams and the nearest exam): Intro to Data Communication (372-1-3041)
- [x] Claude or OpenAI as the main model: Claude (see DECISIONS.md)
- [ ] Study hours and daily maximum for scheduling

## Dashboard link and portfolio

**Dashboard link:** the coach exposes a small MCP server with `get_study_plan`, `get_weak_topics` and `get_upcoming_exams`. The personal dashboard consumes them and shows study blocks and weak spots in its Today and This week sections. Two separate repos, one defined interface.

**In the portfolio**

- **CV line:** RAG and LangGraph study coach with past-exam analysis, a mastery model, spaced repetition and cross-course time allocation; question-classification accuracy X and grading accuracy Y, measured with evals.
- **README:** the flow diagram, a GIF of a practice session, the eval table, and a demo on an open course (not BGU material).
- **Interview stories:**
  - Why mastery, scheduling and allocation live in code while the model only explains.
  - How the tutor goes beyond the slides without drifting: source labels, course-anchored notation, and correctness and consistency evals.
  - I used it myself during exams, and what I learned from that.
