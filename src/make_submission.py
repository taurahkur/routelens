"""Build a structurally valid Markdown submission from answers.

The challenge rejects an invalid file structure outright, so the ID skeleton has
to be right before any answer quality matters. This module treats
``SampleSubmission.md`` as the authoritative ID list and refuses to emit a file
that does not match it exactly.

Usage:
    python src/make_submission.py --data data --out out/submission.md
    python src/make_submission.py --answers answers.json --data data --out out/submission.md

``answers.json`` maps a question ID to either a string (answer text only) or an
object ``{"answer": str, "evidence": [{"source_id","locator","claim"}]}``.
Questions without an answer get a declared-insufficiency line, which keeps the
structure valid and avoids inventing unsupported claims.
"""

import argparse
import csv
import json
import re
from pathlib import Path

FALLBACK = (
    "Insufficient information in the supplied sources to answer this question."
)

ID_HEADING = re.compile(r"^##\s+([0-9a-fA-F-]{36})\s*$")


def authoritative_ids(sample_md: Path) -> list[str]:
    """Read the required ID order from the provided submission template."""
    ids: list[str] = []
    for line in sample_md.read_text(encoding="utf-8").splitlines():
        match = ID_HEADING.match(line.strip())
        if match:
            ids.append(match.group(1))
    return ids


def load_questions(data_dir: Path) -> dict[str, dict]:
    path = data_dir / "Test.csv"
    with path.open(newline="", encoding="utf-8") as handle:
        return {row["ID"]: row for row in csv.DictReader(handle)}


def load_answers(path: Path | None) -> dict:
    if path is None or not path.exists():
        return {}
    return json.loads(path.read_text(encoding="utf-8"))


def render_block(qid: str, entry) -> str:
    if isinstance(entry, str):
        answer, evidence = entry, []
    elif isinstance(entry, dict):
        answer = entry.get("answer", FALLBACK)
        evidence = entry.get("evidence", [])
    else:
        answer, evidence = FALLBACK, []

    lines = [f"## {qid}", "", answer.strip(), "", "### Evidence"]
    if evidence:
        for item in evidence:
            lines.append(
                f"- {item['source_id']} | {item['locator']} | {item['claim']}"
            )
    else:
        # Keep the template's three-field shape even when nothing supports the
        # answer, so the block stays structurally uniform.
        lines.append("- none | none | no supporting source retrieved for this question")
    return "\n".join(lines)


def validate(ids: list[str], questions: dict[str, dict]) -> list[str]:
    problems: list[str] = []
    if len(ids) != len(set(ids)):
        seen, dupes = set(), set()
        for qid in ids:
            (dupes if qid in seen else seen).add(qid)
        problems.append(f"template has duplicate IDs: {sorted(dupes)[:3]}")
    missing = set(questions) - set(ids)
    extra = set(ids) - set(questions)
    if missing:
        problems.append(f"{len(missing)} Test.csv IDs absent from template")
    if extra:
        problems.append(f"{len(extra)} template IDs absent from Test.csv")
    return problems


def build(data_dir: Path, answers: dict, sample: Path) -> tuple[str, dict]:
    ids = authoritative_ids(sample)
    questions = load_questions(data_dir)
    problems = validate(ids, questions)
    if problems:
        raise SystemExit("refusing to write: " + "; ".join(problems))

    blocks = ["# Submission", ""]
    answered = 0
    for qid in ids:
        entry = answers.get(qid)
        if entry:
            answered += 1
        blocks.append(render_block(qid, entry))
        blocks.append("")
    stats = {
        "ids": len(ids),
        "answered": answered,
        "fallback": len(ids) - answered,
        "domains": {},
    }
    for qid, row in questions.items():
        stats["domains"][row["Domain"]] = stats["domains"].get(row["Domain"], 0) + 1
    return "\n".join(blocks).rstrip() + "\n", stats


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--data", default="data")
    parser.add_argument("--out", default="out/submission.md")
    parser.add_argument("--answers", default=None)
    args = parser.parse_args()

    data_dir = Path(args.data)
    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)

    text, stats = build(
        data_dir, load_answers(Path(args.answers) if args.answers else None),
        data_dir / "SampleSubmission.md",
    )
    out.write_text(text, encoding="utf-8")
    print(
        f"wrote {out} | ids={stats['ids']} answered={stats['answered']} "
        f"fallback={stats['fallback']}"
    )
    print("domains:", stats["domains"])


if __name__ == "__main__":
    main()
