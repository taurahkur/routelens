"""End-to-end skeleton: retrieve -> compute -> compose -> write submission file.

The composer below is a deterministic template. That is deliberate: it lets the
pipeline be tested without a model, and it shows where the single <=3B-parameter
model is allowed to speak. Swap ``compose_answer`` for a model call that charges
``CallBudget.charge(...)`` and it stays within the published limits by
construction.
"""

import csv
import json
from pathlib import Path

import calculator
import fixtures
from budget import CallBudget
from ledger import Evidence, EvidenceLedger
from retriever import HybridRetriever

# Below this combined score the sources are treated as not answering the question.
MIN_SCORE = 0.15
REFUSAL = "Insufficient information in the approved municipal sources."


def compose_answer(question: dict, hits, ledger: EvidenceLedger, budget: CallBudget) -> str:
    budget.charge(generated_tokens=120, label=f"compose:{question['id']}")

    if not hits or hits[0][1] < MIN_SCORE:
        return REFUSAL

    parts: list[str] = []
    compute = question.get("compute")
    if compute:
        result = calculator.frequency_delta(
            compute["before"], compute["after"], compute["unit"]
        )
        claim = (
            f"Service frequency changed by {calculator.format_value(result)} "
            f"(from {compute['before']:g} to {compute['after']:g} {compute['unit']})"
        )
        parts.append(claim)
        source = next(
            (c for c, _ in hits if c.source_id == compute["source_id"]), hits[0][0]
        )
        ledger.add(
            Evidence(
                claim=claim,
                source_id=source.source_id,
                locator=source.locator,
                as_of=source.as_of,
                unit=result["unit"],
                produced_by=result["method"],
            )
        )
    else:
        chunk = hits[0][0]
        quote = chunk.text.strip()
        claim = f"The approved source reports: {quote}"
        parts.append(claim)
        ledger.add(
            Evidence(
                claim=claim,
                source_id=chunk.source_id,
                locator=chunk.locator,
                as_of=chunk.as_of,
                unit=chunk.unit,
                produced_by="model:template",
                quote=quote,
            )
        )

    # A missing source is stated, never inferred (see use case brief).
    if compute and not any(c.source_id == compute["source_id"] for c, _ in hits):
        parts.append("The baseline figure could not be confirmed in the retrieved sources.")

    return " ".join(parts)


def answer_question(question: dict, retriever: HybridRetriever) -> dict:
    budget = CallBudget()
    ledger = EvidenceLedger({c.source_id for c in retriever.chunks})
    hits = retriever.search(question["question"], filters=question.get("filters"), k=3)
    answer = compose_answer(question, hits, ledger, budget)
    return {
        "question_id": question["id"],
        "answer": answer,
        "evidence": json.dumps(ledger.to_rows(), ensure_ascii=False),
        "calls_used": budget.calls,
        "tokens_used": budget.tokens,
    }


def main(output: str | Path = "submission.csv") -> list[dict]:
    retriever = HybridRetriever(fixtures.DOCS)
    rows = [answer_question(q, retriever) for q in fixtures.QUESTIONS]
    path = Path(output)
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    return rows


if __name__ == "__main__":
    written = main()
    print(f"wrote {len(written)} rows to submission.csv")
