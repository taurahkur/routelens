"""Validate a Markdown submission against the official template.

An invalid structure is rejected outright by the platform, so this check runs
before any upload. It compares the submission against ``SampleSubmission.md``
rather than against ``Test.csv``, because the template is the authoritative
list and order of identifiers.

Usage:
    python src/validate_submission.py --data data --submission out/submission.md
"""

import argparse
import re
import sys
from pathlib import Path

ID_HEADING = re.compile(r"^##\s+([0-9a-fA-F-]{36})\s*$")
EVIDENCE_HEADING = re.compile(r"^###\s+Evidence\s*$")


def parse_template(path: Path) -> list[str]:
    return [
        m.group(1) for line in path.read_text(encoding="utf-8").splitlines()
        if (m := ID_HEADING.match(line.strip()))
    ]


def parse_submission(path: Path) -> tuple[list[str], dict[str, dict]]:
    ids: list[str] = []
    blocks: dict[str, dict] = {}
    current = None
    section = "answer"
    for line in path.read_text(encoding="utf-8").splitlines():
        stripped = line.strip()
        m = ID_HEADING.match(stripped)
        if m:
            current = m.group(1)
            ids.append(current)
            blocks[current] = {"answer": [], "evidence": []}
            section = "answer"
            continue
        if EVIDENCE_HEADING.match(stripped):
            section = "evidence"
            continue
        if current:
            if section == "answer":
                blocks[current]["answer"].append(line)
            elif stripped.startswith("- "):
                blocks[current]["evidence"].append(stripped[2:].strip())
    return ids, blocks


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", default="data")
    ap.add_argument("--submission", default="out/submission.md")
    args = ap.parse_args()

    template_ids = parse_template(Path(args.data) / "SampleSubmission.md")
    got_ids, blocks = parse_submission(Path(args.submission))

    problems: list[str] = []

    if len(got_ids) != len(template_ids):
        problems.append(f"ID count {len(got_ids)} != template {len(template_ids)}")

    duplicates = {i for i in got_ids if got_ids.count(i) > 1}
    if duplicates:
        problems.append(f"duplicate IDs: {sorted(duplicates)[:3]}")

    missing = [i for i in template_ids if i not in blocks]
    if missing:
        problems.append(f"{len(missing)} template IDs missing from submission")

    extra = [i for i in got_ids if i not in set(template_ids)]
    if extra:
        problems.append(f"{len(extra)} IDs not in template")

    if got_ids != template_ids:
        first = next(
            (k for k, (a, b) in enumerate(zip(got_ids, template_ids)) if a != b), None
        )
        problems.append(f"order differs from template at position {first}")

    empty_answer = [i for i, b in blocks.items() if not "".join(b["answer"]).strip()]
    if empty_answer:
        problems.append(f"{len(empty_answer)} blocks with empty answer")

    no_evidence = [i for i, b in blocks.items() if not b["evidence"]]
    bad_evidence = [
        i for i, b in blocks.items()
        if b["evidence"] and any(field not in line for line in b["evidence"] for field in ["|"])
    ]

    print(f"template IDs : {len(template_ids)}")
    print(f"submission   : {len(got_ids)} blocks")
    print(f"empty answer : {len(empty_answer)}")
    print(f"no evidence  : {len(no_evidence)}")
    print(f"malformed evidence lines: {len(bad_evidence)}")

    if problems:
        print("\nSTRUCTURE INVALID")
        for p in problems:
            print(" -", p)
        return 1

    print("\nSTRUCTURE VALID")
    return 0


if __name__ == "__main__":
    sys.exit(main())
