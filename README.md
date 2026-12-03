# RouteLens

**A governed evidence assistant for municipal transit review.**

RouteLens answers a planner's question over approved city sources and returns an answer in which **every claim is bound to a source record** — and every number is computed in code, not by the language model.

This repository is the working skeleton for the technical assessment of the *GenAI for Good Challenge: Cities Edition* (IEEE Humanitarian Technologies × UNDP), use case: **Transit Route Planning AI Assistant, Pristina**.

---

## Why it exists

The use case brief names the gap precisely: *evidence synthesis, not data collection*. The city already runs the platforms a route review needs. What is slow is pulling routes, traffic data and resident complaints into one review-ready brief.

A general chatbot is the wrong answer to that problem, because it invents numbers and cannot show provenance. RouteLens is built around the opposite assumption: **the model may write, but it may not compute, and it may not assert anything it cannot cite.**

## Three invariants

| Invariant | Where it lives |
|---|---|
| No number comes from the model | `src/calculator.py` returns `value`, `unit`, `basis_unit`, `method` and a human-readable `detail` |
| No claim without a source | `src/ledger.py` rejects unknown `source_id`s and rejects model claims without a verbatim quote |
| Budgets cannot be exceeded silently | `src/budget.py` raises `BudgetExceeded` at the published 15-call / 12,000-token limits |

## Quickstart

```bash
python src/selftest.py     # 22 checks, no dependencies
python src/run.py          # writes submission.csv from the synthetic fixtures
```

Requires Python 3.10+. **No third-party packages** — deliberate, because the challenge requires fully open-source tooling and reproducible runs.

## What each module does

| File | Role |
|---|---|
| `src/retriever.py` | Hybrid retrieval: BM25 + character-trigram overlap, metadata filters, content-word gate so stopwords cannot retrieve |
| `src/calculator.py` | Deterministic computations (frequency delta, coverage ratio, per-capita) with explicit units |
| `src/ledger.py` | Evidence ledger: source validation, quote requirement for model claims |
| `src/budget.py` | Per-question call and token budget enforcement |
| `src/run.py` | Orchestration: retrieve → compute → compose → CSV |
| `src/fixtures.py` | Synthetic documents and questions used by the self-test |
| `src/selftest.py` | 22 assertions covering retrieval, arithmetic, provenance and budget limits |

## Status

This is a **skeleton**, not a submission.

- The corpus is synthetic (4 invented records); the real source set is released on the Zindi Data tab.
- Retrieval uses a trigram proxy for dense search. In production this becomes a multilingual encoder (e.g. bge-m3) plus a cross-encoder reranker — the `search()` contract does not change.
- Generation is a deterministic template. It is replaced by a single model within the parameter budget; every call must pass through `CallBudget.charge()`.
- The submission schema is provisional until the official format is confirmed.

## Design notes

- **The router does not call a model.** Intent classification is the cheap part; spending a generative call to decide what kind of question it is wastes the budget that should go to answering.
- **Refusal is a feature.** When retrieval scores fall below threshold, or a required source is missing for a corridor, the answer says *insufficient information* rather than inferring.
- **Units and scope are checked, not assumed.** Most costly municipal errors are unit errors (kWh vs MWh, trips/day vs trips/hour) or scope errors (city vs neighbourhood).

## Roadmap

1. Replace fixtures with the released source set.
2. Swap trigram for multilingual dense retrieval and add reranking.
3. Implement the intent router as a trained classifier over a labelled question set.
4. Wire `compose_answer` to the model, with the budget guard in front of every call.
5. Add the evaluation harness: labelled questions, unsupported-claim audit, calibration tracking.

## License

Apache License 2.0 — see [LICENSE](LICENSE). Required by the challenge rules for all produced code, data and documentation.
