# Zycus Support AI 🤖
### Evidence-Grounded Support Intelligence & TAM Account Health

**Intelligent ticket triage. Evidence-backed account insights. Reliable AI workflows.**

Zycus Support AI is an AI engineering project that implements two support-intelligence workflows:

1. **Intelligent Ticket Triage:** Classifies and prioritizes support tickets, retrieves relevant knowledge-base guidance, identifies routing signals, and drafts grounded first responses.
2. **TAM Account Health:** Analyses account records and historical support activity to identify risks and generate evidence-backed, QBR-ready account summaries.

The system combines structured LLM reasoning with deterministic retrieval, validation, and fallback mechanisms to improve reliability and prevent unsupported claims.

---

## 🎯 Problem Statement

Support teams often need to process large volumes of tickets while maintaining consistent prioritization, accurate routing, and useful customer communication.

Technical Account Managers also need to understand account health by examining historical ticket activity, open issues, and recurring risks.

Zycus Support AI explores how AI-assisted workflows can support these activities while keeping evidence verification and deterministic business logic within the application.

---

## ✨ Core Capabilities

### 1. Intelligent Ticket Triage

The ticket-triage workflow:

- Validates incoming ticket information.
- Redacts identifiable email and phone patterns before optional external LLM calls.
- Retrieves relevant knowledge-base content using deterministic TF-IDF retrieval.
- Generates structured classification and prioritization.
- Identifies urgency, product area, issue category, and responder team.
- Produces an evidence-grounded first-response draft.
- Includes deterministic fallback behaviour when an LLM is unavailable.

### 2. TAM Account Health

The account-health workflow:

- Retrieves the requested account record.
- Builds a deterministic 90-day ticket window from the supplied dataset.
- Identifies evidence-backed risks and flagged issues.
- Generates an executive account summary.
- Produces recommended TAM talking points.
- Verifies ticket references against the original source records before returning results.

### 3. Reliability & Guardrails

- Strict Pydantic output schemas.
- Deterministic retrieval and evidence verification.
- Prompt-injection-aware handling of untrusted ticket text.
- LLM response validation.
- No-network deterministic fallback.
- Automated evaluation and CI workflows.

---

## 🏗️ System Architecture

### High-level workflow

```mermaid
flowchart TD
    A[Incoming Support Data] --> B[Input Validation]
    B --> C[PII Redaction]

    C --> D[Deterministic Retrieval]
    C --> E[Candidate Signal Extraction]

    D --> F[Structured LLM Processing]
    E --> F

    F --> G[Pydantic Schema Validation]
    G --> H{Output Valid?}

    H -->|Yes| I[Guardrails & Evidence Verification]
    H -->|No| J[Deterministic Fallback]

    I --> K[Final Structured Response]
    J --> K
```

### Ticket Triage

```mermaid
flowchart TD
    A[Support Ticket] --> B[Validate & Redact]
    B --> C[Knowledge Base Retrieval]
    B --> D[Candidate Signals]
    C --> E[LLM Classification]
    D --> E
    E --> F[Schema Validation]
    F --> G[Guardrails & Fallback]
    G --> H[Prioritized Ticket + Response Draft]
```

### TAM Account Health

```mermaid
flowchart TD
    A[Account ID] --> B[Account Lookup]
    B --> C[Dataset-Derived 90-Day Window]
    C --> D[Ticket Evidence Extraction]
    D --> E[Structured LLM Synthesis]
    E --> F[Quote & Evidence Verification]
    F --> G[QBR-Ready Account Brief]
```

---

## 🧠 Engineering Decisions

| Design Decision | Reason |
|---|---|
| Deterministic TF-IDF retrieval | Appropriate for the supplied, relatively small knowledge base |
| Structured LLM outputs | Enforces predictable response contracts |
| Pydantic validation | Rejects malformed or unexpected model responses |
| Deterministic fallback | Keeps the application usable without an LLM API key |
| Dataset-derived reference dates | Makes the 90-day account window reproducible |
| Evidence verification | Prevents unsupported ticket and account-risk claims |
| Untrusted-input handling | Reduces prompt-injection risks |

The LLM handles probabilistic classification and synthesis, while retrieval, validation, and evidence verification remain deterministic wherever practical.

---

## 📦 Dataset

The project uses the supplied synthetic starter dataset:

| Dataset Component | Quantity |
|---|---:|
| Synthetic support tickets | 500 |
| Synthetic account summaries | 50 |
| Knowledge-base documents | 9 |

The knowledge base includes documentation covering:

- Products
- Troubleshooting
- Billing
- Onboarding

No external or live customer data is used.

Some ticket account IDs intentionally have no matching account record. The application handles these gaps without inventing account information.

### Validate the dataset

```bash
python scripts/validate_dataset.py
```

---

## 🧰 Technology Stack

| Category | Technologies |
|---|---|
| Language | Python |
| Backend Framework | FastAPI |
| UI | Streamlit |
| AI Integration | Groq LLM |
| Retrieval | TF-IDF |
| Validation | Pydantic |
| Testing | pytest |
| Documentation | OpenAPI / Swagger |
| CI | GitHub Actions |
| Data | JSON |
| Configuration | Environment variables |

---

## 🗂️ Project Structure

```text
zycus-support-ai/
│
├── .github/
│   └── workflows/
│       └── eval.yml
│
├── data/
│   ├── tickets.json
│   └── accounts.json
│
├── knowledge-base/
│   ├── products/
│   ├── troubleshooting/
│   ├── billing/
│   └── onboarding/
│
├── scripts/
│   └── validate_dataset.py
│
├── src/
│   ├── app.py
│   ├── schemas.py
│   ├── llm_client.py
│   ├── task1_triage.py
│   ├── task2_tam_summary.py
│   ├── eval_harness.py
│   └── streamlit_app.py
│
├── tests/
│
├── .env.example
├── DATASET_NOTICE.md
├── DATA_SCHEMA.md
├── DESIGN_NOTE.md
├── PROMPT_CHANGELOG.md
├── requirements.txt
└── README.md
```

---

## 🚀 Getting Started

### Prerequisites

- Python 3.10+
- pip
- Git
- Optional: Groq API key

### 1. Clone the repository

```bash
git clone https://github.com/prinithlejose153-cmyk/zycus-support-ai.git
cd zycus-support-ai
```

### 2. Create a virtual environment

**Windows PowerShell**

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

**macOS / Linux**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure the environment

Copy the example configuration:

```bash
cp .env.example .env
```

Add your Groq API key to the local `.env` file if you want to use the LLM-powered path.

```env
GROQ_API_KEY=your_api_key_here
```

Never commit `.env` files or API credentials.

The deterministic fallback allows the application and its tests to run without an LLM key.

---

## ▶️ Running the Application

### Start the FastAPI service

```bash
uvicorn src.app:app --reload
```

API documentation:

- Swagger UI: `http://127.0.0.1:8000/docs`
- ReDoc: `http://127.0.0.1:8000/redoc`

### Start the Streamlit interface

```bash
streamlit run src/streamlit_app.py
```

---

## 🔌 API Workflows

### Workflow 1 — Intelligent Ticket Triage

**Endpoint:** `POST /triage`

Example request:

```json
{
  "subject": "SSO login keeps failing",
  "body": "Several users cannot authenticate after an SSO configuration change.",
  "product": "SecureVault"
}
```

The response is designed to include:

- Product area
- Issue category
- P1–P4 urgency and reasoning
- Knowledge-base match and score
- Responder team
- Churn-risk signal
- Grounded first-response draft
- Prompt/backend metadata

### Workflow 2 — TAM Account Health

**Endpoint:** `GET /account-brief/{account_id}`

Example:

```http
GET /account-brief/ACC-3336
```

The account brief contains:

1. Executive summary.
2. Open risks and flagged issues.
3. Evidence-backed ticket flags.
4. Recommended TAM talking points.

Ticket flags are checked against the original source ticket before they are returned.

---

## 🧪 Evaluation & Testing

The repository includes an evaluation harness covering both workflows.

Run the automated tests:

```bash
pytest -q
```

Run the evaluation harness:

```bash
python -m src.eval_harness
```

The harness includes:

| Workflow | Evaluation Cases |
|---|---:|
| Intelligent Ticket Triage | 8 |
| TAM Account Health | 8 |
| Total | 16 |

Evaluation coverage includes:

- Adversarial inputs.
- Real supplied dataset records.
- Deterministic output checks.
- Evidence verification.
- Fallback behaviour.

The evaluation harness generates:

```text
eval_report.json
eval_report.md
```

The supplied ticket labels are treated as evaluation metadata rather than being injected into inference inputs.

---

## 📸 Screenshots & Demonstration

Add screenshots from the actual running application to:

```text
assets/
└── screenshots/
    ├── streamlit-dashboard.png
    ├── ticket-triage.png
    ├── account-health.png
    ├── swagger-api.png
    └── evaluation-report.png
```

Embed them in the README when available:

```markdown
![Dashboard](assets/screenshots/streamlit-dashboard.png)

![Ticket Triage](assets/screenshots/ticket-triage.png)

![Account Health](assets/screenshots/account-health.png)

![API Documentation](assets/screenshots/swagger-api.png)
```

---

## 🔐 Security & Data Handling

Security and data integrity are important parts of the implementation.

- Environment secrets are excluded from Git.
- Credentials are not hardcoded into source files.
- Ticket content is treated as untrusted input.
- Obvious email and phone patterns are redacted before optional external LLM calls.
- Only fields needed for synthesis are sent through the LLM path.
- Pydantic schemas validate structured model outputs.
- Evidence verification checks returned ticket references against source records.

For production deployment, additional controls such as approved enterprise LLM endpoints, encryption, least-privilege access, audit logging, and defined data-retention policies should be implemented.

---

## ⚖️ Limitations & Future Improvements

### Current limitations

- Uses a supplied synthetic dataset rather than live support-system data.
- Uses local JSON data access.
- TF-IDF retrieval is appropriate for the current small knowledge base but may need a different indexing strategy at larger scale.
- LLM output quality depends on the configured model and provider availability.

### Potential future improvements

- Persistent indexed storage for tickets and accounts.
- Knowledge-base index caching.
- Bounded concurrent LLM requests.
- Retrieval-quality monitoring.
- Latency and fallback-rate dashboards.
- Expanded evaluation datasets.
- Enterprise authentication and audit controls.

---

## 📚 Additional Documentation

Explore the supporting engineering documentation:

- `DESIGN_NOTE.md` — Failure modes, trade-offs, and scaling considerations.
- `DATA_SCHEMA.md` — Dataset structure.
- `DATASET_NOTICE.md` — Dataset usage notice.
- `PROMPT_CHANGELOG.md` — Prompt evolution.
- `eval_report.md` — Evaluation results.
- `SUBMISSION_CHECKLIST.md` — Submission validation.

---

## 👨‍💻 Author

**Lejose Prinith**

Python Backend Engineer | Applied AI Engineer

- GitHub: [@prinithlejose153-cmyk](https://github.com/prinithlejose153-cmyk)
- LinkedIn: [Lejose Prinith](https://linkedin.com/in/lejose-prinith)
- Email: [prinithlejose.153@gmail.com](mailto:prinithlejose.153@gmail.com)

---

*Built to explore practical AI engineering, deterministic validation, and evidence-grounded support automation.*
