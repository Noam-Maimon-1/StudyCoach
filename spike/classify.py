"""Phase 0 spike: classify past-exam questions with Claude into a validated Pydantic object.

Throwaway script: no DB, no tests, no API endpoint.
Run from the repo root:  uv run python spike/classify.py
"""

import sys
from enum import Enum
from pathlib import Path

import anthropic
from pydantic import BaseModel, Field, ValidationError
from pydantic_settings import BaseSettings, SettingsConfigDict

QUESTIONS_FILE = Path(__file__).parent / "questions.txt"
COURSE = "Intro to Data Communication (372-1-3041)"
MODEL = "claude-opus-5-5"
# USD per million tokens for claude-opus-5-5. Output includes thinking tokens.
PRICE_IN, PRICE_OUT = 4.00, 20.00


class QuestionType(str, Enum):
    multiple_choice = "multiple_choice"
    open = "open"
    calculation = "calculation"
    proof = "proof"


class QuestionClassification(BaseModel):
    topic: str = Field(
        description="Short English topic name, e.g. 'TCP congestion control'"
    )
    type: QuestionType
    points: int | None = Field(
        description="Points stated in the question text; null if not stated"
    )
    # ge/le can't be enforced by the API's schema, so the SDK checks them locally.
    confidence: float = Field(
        ge=0, le=1, description="Your confidence in this classification"
    )


SYSTEM = f"""You classify university exam questions from the course {COURSE}.
Questions may be in Hebrew and contain formulas. Return:
- topic: a short English name for the main course topic the question tests.
- type, by what the student must do to answer:
  - calculation: the answer requires a numeric computation, even if it is then picked from options
  - multiple_choice: pick an option by reasoning, without computing a number
  - open: a written answer or explanation, no options given
  - proof: a formal proof or derivation
- points: only if the question text states them; otherwise null. Never guess.
- confidence: 0 to 1."""


class _Env(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")
    anthropic_api_key: str


def load_questions(path: Path) -> list[str]:
    """Split on '---' lines and drop '#' comment lines and empty blocks."""
    blocks, current = [], []
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.strip() == "---":
            blocks.append(current)
            current = []
        elif not line.startswith("#"):
            current.append(line)
    blocks.append(current)
    return [text for b in blocks if (text := "\n".join(b).strip())]


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")  # Hebrew in the Windows console
    client = anthropic.Anthropic(api_key=_Env().anthropic_api_key)
    questions = load_questions(QUESTIONS_FILE)

    total_in = total_out = ok = 0
    for i, question in enumerate(questions, 1):
        print(f"\n[{i}/{len(questions)}] {question[:80].replace(chr(10), ' ')}")
        try:
            response = client.beta.messages.parse(
                model=MODEL,
                max_tokens=4096,
                system=SYSTEM,
                messages=[{"role": "user", "content": question}],
                output_format=QuestionClassification,
                output_config={"effort": "low"},
                # If a safety classifier declines, the API retries on a fallback model.
                betas=["server-side-fallback-2026-07-01"],
                fallbacks="default",
            )
        except ValidationError as exc:
            # The model's JSON didn't satisfy the Pydantic model (e.g. confidence > 1).
            # Token usage for this call is lost with the exception.
            print(f"  INVALID: {exc.errors()}")
            continue
        except anthropic.APIError as exc:
            print(f"  API ERROR: {exc}")
            continue

        usage = response.usage
        total_in += usage.input_tokens
        total_out += usage.output_tokens
        print(
            f"  tokens: in={usage.input_tokens} out={usage.output_tokens} model={response.model}"
        )

        if response.stop_reason != "end_turn" or response.parsed_output is None:
            print(f"  NO RESULT: stop_reason={response.stop_reason}")
            continue
        ok += 1
        print(f"  -> {response.parsed_output.model_dump(mode='json')}")

    cost = total_in / 1e6 * PRICE_IN + total_out / 1e6 * PRICE_OUT
    print(f"\nValid: {ok}/{len(questions)}")
    print(f"Total tokens: in={total_in} out={total_out}  estimated cost: ${cost:.4f}")


if __name__ == "__main__":
    main()
