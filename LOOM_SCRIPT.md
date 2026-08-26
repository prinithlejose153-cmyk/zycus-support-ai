# Loom Walkthrough Script — 8–10 minutes

The recruiter email asks for four areas: approach, methodology/tools, implementation process, and key decisions/outcomes. The assignment PDF says 3–6 minutes, so target about 8–10 minutes to satisfy the more specific email instruction.

## 1. Approach — ~1 minute

"I broke the assignment into four production-oriented components: ticket triage, TAM account synthesis, evaluation, and the design note. I treated evaluation and evidence grounding as first-class parts of the architecture rather than adding them at the end."

Show the architecture diagram in the README.

Explain the key principle:

"I separate deterministic evidence and retrieval from probabilistic LLM synthesis. That means the model can improve classification and narrative quality without becoming the source of truth for customer evidence."

## 2. Methodology and tools — ~1.5 minutes

Show:
- `src/task1_triage.py`
- `src/task2_tam_summary.py`
- `src/llm_client.py`
- `src/schemas.py`

Say:

"The implementation uses Python, FastAPI, Pydantic and scikit-learn TF-IDF retrieval. The knowledge base is small, so I deliberately avoided unnecessary vector infrastructure."

"The LLM layer is provider-agnostic. When configured, it uses a structured JSON response with temperature zero and a fixed seed where supported. Tests and CI use a deterministic no-network fallback, so the project remains reproducible without credentials."

Mention prompt versions and `PROMPT_CHANGELOG.md`.

## 3. Task 1 live demo — ~2 minutes

Run the API or Streamlit UI.

Use an example such as:

Subject: `PO approval stuck`

Body: `Production is down for us, our entire team is blocked, we cannot process any invoices right now.`

Show:
- P1
- product area
- issue category
- reasoning
- KB match
- responder team
- first-response draft

Then explain:

"The KB is retrieved deterministically first. The LLM is given the retrieved evidence and is explicitly instructed not to invent product behavior or follow instructions embedded inside customer text."

Show the adversarial test containing prompt-injection-style wording.

## 4. Task 2 live demo — ~2 minutes

Open an account brief.

Show:
- executive summary
- open risks
- flagged tickets
- exact quotes
- talking points

Explain:

"The 90-day window is based on the dataset's latest ticket timestamp rather than wall-clock time. That makes the same input deterministic regardless of when the evaluator runs it."

Then show the quote verification logic:

"Risk evidence is extracted deterministically. If the model returns a quote that does not exactly match the source ticket, it is discarded."

## 5. Evaluation — ~1.5 minutes

Run:

```bash
pytest -q
python scripts/validate_dataset.py
python -m src.eval_harness
```

Show the generated `eval_report.md` and `eval_report.json`.

Point out:
- 8 Task 1 cases
- 8 Task 2 cases
- adversarial cases
- determinism test
- quote verification
- pass/fail and 0–1 quality score

Do not claim the evaluation proves production correctness. Say:

"These are regression and acceptance tests for the supplied task scope, not a substitute for production monitoring."

## 6. Key decisions and outcomes — ~1 minute

Highlight:

1. Lightweight TF-IDF retrieval because the KB is small.
2. Deterministic evidence layer before LLM synthesis.
3. Structured output validation with Pydantic.
4. Prompt-injection defense because ticket content is untrusted.
5. Deterministic 90-day filtering for reproducibility.
6. PII minimization/redaction before the optional external LLM path.
7. CI runs tests and evaluations without requiring a secret.

Then point to `DESIGN_NOTE.md` for failure modes, latency/quality trade-off, data sensitivity and scaling.

## 7. Close — ~30 seconds

"The repository is designed so a clean install can run the API, UI, tests and evaluation harness. The main production extensions I would make at larger scale are an indexed datastore, cached retrieval index, bounded LLM concurrency, stronger observability and calibrated human-review thresholds."

Finish by showing the clean repository root and GitHub Actions workflow.
