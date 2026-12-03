"""Self-test for the pipeline skeleton. Run: py selftest.py

Covers the four things that destroy a Zindi score: wrong source retrieved,
arithmetic done by the model, citation to a source that does not say it, and
silently exceeding the 15-call / 12,000-token budget.
"""

import csv
import json
import tempfile
from pathlib import Path

import calculator
import fixtures
import run
from budget import BudgetExceeded, CallBudget
from ledger import Evidence, EvidenceLedger, UnsupportedClaim
from retriever import HybridRetriever

failures: list[str] = []


def check(name: str, condition: bool, detail: str = "") -> None:
    if condition:
        print(f"  ok   {name}")
    else:
        failures.append(f"{name} {detail}".strip())
        print(f"  FAIL {name} {detail}")


print("retrieval")
retriever = HybridRetriever(fixtures.DOCS)
hits = retriever.search(fixtures.QUESTIONS[0]["question"], filters={"domain": "transit"}, k=3)
ids = [c.source_id for c, _ in hits]
check("both frequency tables retrieved", {"pt_routes_2024_q4", "pt_routes_2023_q4"} <= set(ids), str(ids))
check("metadata filter respected", all(c.meta["domain"] == "transit" for c, _ in hits))

feedback = retriever.search("waiting times in Kalabria", filters={"domain": "feedback"}, k=3)
check("single-domain filter isolates the complaint", [c.source_id for c, _ in feedback] == ["complaints_2025"])

out_of_scope = retriever.search("What is the capital of France?")
check("stopwords alone do not retrieve", out_of_scope == [], str([c.source_id for c, _ in out_of_scope]))

print("calculator")
delta = calculator.frequency_delta(1200, 984)
check("frequency delta value", delta["value"] == -18.0, str(delta))
check("unit is carried", delta["unit"] == "%" and delta["basis_unit"] == "trips/day")
check("rendered with sign and unit", calculator.format_value(delta) == "-18%", calculator.format_value(delta))
for bad in ((0, 10), (-5, 1)):
    try:
        calculator.frequency_delta(*bad)
    except calculator.CalculationError:
        pass
    else:
        check(f"rejects invalid baseline {bad}", False)

print("ledger")
ledger = EvidenceLedger({"pt_routes_2024_q4"})
ledger.add(
    Evidence(
        claim="c",
        source_id="pt_routes_2024_q4",
        locator="row 42",
        as_of="2024-12-31",
        unit="trips/day",
        produced_by="calculator.frequency_delta.v1",
    )
)
check("calculator claim accepted without quote", len(ledger.items) == 1)

try:
    ledger.add(Evidence("c", "ghost_source", "", "", "", "model:x", quote="q"))
except UnsupportedClaim:
    check("unknown source rejected", True)
else:
    check("unknown source rejected", False)

try:
    ledger.add(Evidence("c", "pt_routes_2024_q4", "", "", "", "model:x"))
except UnsupportedClaim:
    check("model claim without quote rejected", True)
else:
    check("model claim without quote rejected", False)

print("budget")
budget = CallBudget()
for i in range(15):
    budget.charge(100, f"step{i}")
check("15 calls allowed", budget.calls == 15)
try:
    budget.charge(100)
except BudgetExceeded:
    check("16th call blocked", True)
else:
    check("16th call blocked", False)

tight = CallBudget(max_tokens=150)
tight.charge(90)
try:
    tight.charge(90)
except BudgetExceeded:
    check("token cap enforced", True)
else:
    check("token cap enforced", False)

print("end to end")
with tempfile.TemporaryDirectory() as tmp:
    out = Path(tmp) / "submission.csv"
    rows = run.main(out)
    check("one row per question", len(rows) == len(fixtures.QUESTIONS), str(len(rows)))
    check("output file written", out.exists())
    with out.open(newline="", encoding="utf-8") as handle:
        parsed = list(csv.DictReader(handle))
    check("csv has the expected columns", set(parsed[0]) == {"question_id", "answer", "evidence", "calls_used", "tokens_used"})
    q1 = next(r for r in rows if r["question_id"] == "q1")
    check("q1 answer carries the computed figure", "-18%" in q1["answer"], q1["answer"])
    q1_evidence = json.loads(q1["evidence"])
    check("q1 evidence points at the right source", any(e["source_id"] == "pt_routes_2024_q4" for e in q1_evidence))
    check("q1 uses one model call", q1["calls_used"] == 1, str(q1["calls_used"]))
    q3 = next(r for r in rows if r["question_id"] == "q3")
    check("out-of-scope question refused", q3["answer"] == run.REFUSAL, q3["answer"])
    check("refusal shows no evidence", json.loads(q3["evidence"]) == [])
    check("every answer stays inside the call cap", all(r["calls_used"] <= 15 for r in rows))

print()
if failures:
    print(f"{len(failures)} FAILURE(S)")
    for f in failures:
        print(" -", f)
    raise SystemExit(1)
print("all checks passed")
