from typing import Annotated

from fastapi import Depends, FastAPI, HTTPException
from sqlalchemy import text
from sqlalchemy.exc import OperationalError
from sqlalchemy.orm import Session

from study_coach.db import get_session

app = FastAPI(title="Study Coach")


@app.get("/hello")
def hello() -> dict[str, str]:
    return {"message": "hello"}


@app.get("/health/db")
def health_db(
    session: Annotated[Session, Depends(get_session)],
) -> dict[str, str | bool]:
    try:
        session.execute(text("SELECT 1"))
        pgvector = session.execute(
            text("SELECT EXISTS (SELECT 1 FROM pg_extension WHERE extname = 'vector')")
        ).scalar_one()
    except OperationalError as exc:
        raise HTTPException(status_code=503, detail="database unreachable") from exc
    return {"db": "ok", "pgvector": pgvector}
