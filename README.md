# Zycus Support AI — Task Round Submission

AI engineering solution for the two requested workflows:

1. **Intelligent Ticket Triage** — classify, prioritize, route, retrieve relevant KB guidance, and draft a grounded first response.
2. **TAM Account Health** — combine an account record with its deterministic 90-day ticket window, extract evidence-backed risks, and produce a QBR-ready brief.

## Dataset

This repository uses the **starter dataset supplied by Zycus**:
- 500 synthetic support tickets
- 50 synthetic account summaries
- 9 supplied Markdown knowledge-base documents

No external/live data is used. Some ticket `account_id` values intentionally do not have a matching account record; the application handles that data gap without inventing account information.

Validate the package:

```bash
python scripts/validate_dataset.py
```

## Architecture

```text
Ticket
  │
  ├── validation + PII redaction
  │
  ├── deterministic KB retrieval ─────┐
  │                                   │
  └── deterministic candidate signals ├──► structured LLM ─► schema validation
                                      │
                                      └── guardrails / fallback ─► final triage

Account ID
  │
  ├── account lookup
  ├── deterministic dataset-derived 90-day window
  ├── evidence/risk extraction
  └── verified evidence ─► structured LLM synthesis ─► quote verification ─► TAM brief
```

### Engineering choices

- The KB is small, so deterministic TF-IDF retrieval is intentionally preferred over heavyweight vector infrastructure.
- The LLM is used for probabilistic classification/synthesis, while retrieval and evidence verification remain deterministic guardrails.
- LLM outputs are parsed into strict Pydantic schemas.
- Ticket text is explicitly treated as untrusted data to reduce prompt-injection risk.
- Task 2 derives its reference date from the supplied dataset instead of `datetime.now()`, making repeated runs deterministic.
- A deterministic no-network fallback keeps tests and CI reproducible when no LLM key is configured.

## Repository structure

```text
src/
  app.py                  FastAPI entry point
  schemas.py              Pydantic output contracts
  llm_client.py           LLM provider abstraction + fallback
  task1_triage.py         Ticket triage + KB retrieval
  task2_tam_summary.py    TAM account brief + evidence verification
  eval_harness.py         Evaluation harness
  streamlit_app.py        Thin UI
scripts/
  validate_dataset.py     Starter-data contract check
data/
  tickets.json
  accounts.json
knowledge-base/
  products/
  troubleshooting/
  billing/
  onboarding/
tests/
```

## Setup

```bash
python -m venv .venv
# Windows PowerShell
.venv\Scripts\Activate.ps1
# macOS/Linux
# source .venv/bin/activate
pip install -r requirements.txt
```

Optional LLM configuration:

```bash
cp .env.example .env
```

Set `GROQ_API_KEY` only in the local environment. Never commit `.env` or credentials.

Without a key, tests and the application use the deterministic fallback. With a configured key, Task 1 and Task 2 use the structured LLM path with temperature 0 and a fixed seed where supported.

## Task 1 — Intelligent Ticket Triage

### Python

```bash
python -c "from src.task1_triage import triage_ticket; import json; print(json.dumps(triage_ticket({'subject':'SSO login keeps failing','body':'Several users cannot authenticate after an SSO configuration change.','product':'SecureVault'}), indent=2))"
```

The result contains:
- product area
- issue category
- P1–P4 urgency and reason
- KB match and score
- responder team
- churn-risk signal
- grounded first-response draft
- prompt/backend metadata

### API

```bash
uvicorn src.app:app --reload
```

POST `/triage` with JSON containing `subject`, `body`, and optional `product`/`ticket_id`.

## Task 2 — TAM Account Health

Example using a real supplied account:

```bash
python -c "from src.task2_tam_summary import summarize_account; import json; print(json.dumps(summarize_account('ACC-3336'), indent=2))"
```

Or call:

```text
GET /account-brief/{account_id}
```

The brief contains:
1. 3–5 sentence executive summary
2. open risks / flagged issues
3. evidence-backed ticket flags
4. recommended TAM talking points

Every returned ticket flag is checked against the source ticket before it is returned.

## Task 3 — Evaluation Harness

```bash
pytest -q
python -m src.eval_harness
```

The harness contains 8 Task 1 cases and 8 Task 2 cases, including adversarial cases, real supplied records, deterministic-output checks, and evidence verification. It generates `eval_report.json` and `eval_report.md` from the current code.

The supplied ticket labels are treated as evaluation metadata, not injected into the inference input.

## Task 4 — Design Note

See [`DESIGN_NOTE.md`](DESIGN_NOTE.md) for failure modes, latency/quality trade-offs, data sensitivity and scaling to 10× volume.

## Bonus implementation

- **Thin Streamlit UI:** `streamlit run src/streamlit_app.py`
- **CI:** `.github/workflows/eval.yml`
- **Prompt versioning:** `PROMPT_CHANGELOG.md`

Streaming was not prioritized over core correctness and evaluation quality.

## Security and data handling

- `.env` is ignored by Git.
- Credentials are not stored in source code.
- Ticket text is treated as untrusted input.
- Obvious email/phone patterns are redacted before the optional external LLM call.
- Only the account/ticket fields required for synthesis are sent to the LLM path.
- Production deployment should use an approved enterprise endpoint, least-privilege access, encryption, audit logging and a defined retention policy.

## Failure modes and scaling

The main failure modes are incorrect LLM classification, incorrect KB retrieval, and unsupported account-risk claims. Detection and mitigations are documented in `DESIGN_NOTE.md`.

At 10× volume, the first pressure points are in-memory JSON access, retrieval/index caching, concurrent LLM calls, provider rate limits and model cost. A production deployment would move account/ticket access to an indexed datastore, persist the KB index, add bounded concurrency and instrument latency/fallback/retrieval-quality metrics.
