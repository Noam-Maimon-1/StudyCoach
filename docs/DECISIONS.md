# Decisions

One entry per architecture decision. Newest first.

| Date | Decision | Why | Rejected alternative |
| --- | --- | --- | --- |
| 2026-11-28 | Validate every LLM classification with a Pydantic model with a closed Enum for type | Invalid output is rejected, not stored | Free-text fields |
| 2026-11-28 | Use Claude (Anthropic API) as the LLM | Strong reasoning and long context for course material | OpenAI |
| 2026-11-28 | Use uv for dependency management | Fast, single tool for venv + lockfile | Poetry |
| 2026-11-28 | Use Postgres + pgvector for both relational data and embeddings | One DB to run and back up | A separate vector DB (e.g. Qdrant/Pinecone) |
| 2026-11-28 | Streamlit for the MVP UI; React in Phase 5 | Every pre-exam hour goes to features I use | React from day one |
| 2026-11-28 | Tutor anchored in the course, expanding beyond the slides with source labels | Slides are often thin; exams still expect the lecturer's definitions | Answer only from slides; unrestricted model knowledge |
| 2026-11-27 | Mastery, scheduling and allocation in deterministic code | Predictable, testable, explainable | Letting the LLM decide what to study |
| 2026-11-27 | Study Coach as a separate project from the personal dashboard, linked over MCP | Different problem and core tech; two focused portfolio projects | One combined project |
| 2026-11-27 | Use existing LLMs via API (prompting + RAG), no fine-tuning | Course material is knowledge, which RAG handles; fine-tuning changes behaviour, not facts | Fine-tuning a model on course material |
