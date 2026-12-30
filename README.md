# Zycus Support AI 🤖

### Evidence-Grounded Support Intelligence & TAM Account Health

**Smarter ticket triage. Evidence-backed account insights. Reliable AI workflows.**

Zycus Support AI is a Python-based AI engineering solution that implements two intelligent support workflows:

- **Intelligent Ticket Triage:** Classifies, prioritizes, and routes support tickets, retrieves relevant knowledge-base guidance, and generates grounded first-response drafts.
- **TAM Account Health:** Analyses account information and historical support activity to identify risks and generate evidence-backed, QBR-ready account briefs.

The system combines LLM-powered reasoning with deterministic retrieval, structured validation, and evidence verification to make AI-assisted support workflows more reliable and reproducible.

\<p align="center">
&#x20; \<img src="[https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white](https://img.shields.io/badge/Python-3776AB?style=for-the-badge\&logo=python\&logoColor=white)" />
&#x20; \<img src="[https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge\&logo=fastapi\&logoColor=white)" />
&#x20; \<img src="[https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge\&logo=streamlit\&logoColor=white)" />
&#x20; \<img src="[https://img.shields.io/badge/Pydantic-E92063?style=for-the-badge&logo=pydantic&logoColor=white](https://img.shields.io/badge/Pydantic-E92063?style=for-the-badge\&logo=pydantic\&logoColor=white)" />
&#x20; \<img src="[https://img.shields.io/badge/Pytest-0A9EDC?style=for-the-badge&logo=pytest&logoColor=white](https://img.shields.io/badge/Pytest-0A9EDC?style=for-the-badge\&logo=pytest\&logoColor=white)" />
&#x20; \<img src="[https://img.shields.io/badge/GitHub_Actions-2088FF?style=for-the-badge&logo=githubactions&logoColor=white](https://img.shields.io/badge/GitHub_Actions-2088FF?style=for-the-badge\&logo=githubactions\&logoColor=white)" />
\</p>

---

## 📌 The Problem

Customer support teams must process large volumes of tickets while maintaining consistent prioritization, accurate routing, and useful customer communication.

Technical Account Managers also need to understand account health by examining historical support activity, open issues, and recurring risks.

A conventional LLM response is not sufficient for these workflows. They require reliable retrieval, structured decisions, traceable evidence, and predictable failure handling.

**Zycus Support AI explores how AI-assisted reasoning and deterministic application logic can work together to solve these problems.**

---

## ✨ Core Workflows

### 01. Intelligent Ticket Triage

Transforms incoming support tickets into structured triage decisions.

**Capabilities:**

- Validates incoming ticket information.
- Redacts obvious email and phone patterns before optional external LLM calls.
- Retrieves relevant knowledge-base guidance using deterministic TF-IDF retrieval.
- Classifies product areas and issue categories.
- Assigns P1–P4 urgency with supporting reasoning.
- Identifies the appropriate responder team.
- Detects churn-risk signals.
- Generates evidence-grounded first-response drafts.
- Supports deterministic fallback behaviour when an LLM is unavailable.

### 02. TAM Account Health

Converts account and ticket history into actionable account insights.

**Capabilities:**

- Retrieves the requested account record.
- Constructs a deterministic 90-day ticket window from the supplied dataset.
- Extracts evidence-backed risks and flagged issues.
- Generates concise executive account summaries.
- Produces recommended TAM talking points.
- Verifies returned ticket references against original source records.

### 03. AI Reliability & Guardrails

Reliability is built into the application workflow rather than treated as an afterthought.

- Strict Pydantic output schemas.
- Deterministic knowledge-base retrieval.
- Structured LLM output validation.
- Prompt-injection-aware handling of untrusted ticket text.
- Evidence verification for account-health claims.
- Deterministic no-network fallback.
- Reproducible evaluation harness.

---

## 🏗️ System Architecture

The application separates probabilistic LLM reasoning from deterministic retrieval, validation, and evidence verification.

### High-level architecture

```mermaid
flowchart TD
    A["Incoming Support Data"] --> B["Input Validation"]
    B --> C["PII Redaction"]

    C --> D["Deterministic KB Retrieval"]
    C --> E["Candidate Signal Extraction"]

    D --> F["Structured LLM Processing"]
    E --> F

    F --> G["Pydantic Schema Validation"]
    G --> H{"Output Valid?"}

    H -->|Yes| I["Guardrails & Evidence Verification"]
    H -->|No| J["Deterministic Fallback"]

    I --> K["Structured Final Response"]
    J --> K
```

### Workflow 1 — Ticket Triage

```mermaid
flowchart TD
    A["Support Ticket"] --> B["Validation & Redaction"]
    B --> C["Knowledge Base Retrieval"]
    B --> D["Candidate Signal Extraction"]

    C --> E["LLM Classification"]
    D --> E

    E --> F["Schema Validation"]
    F --> G["Guardrails & Fallback"]
    G --> H["Prioritized Ticket"]
    H --> I["Grounded Response Draft"]
```

### Workflow 2 — TAM Account Health

```mermaid
flowchart TD
    A["Account ID"] --> B["Account Lookup"]
    B --> C["Dataset-Derived 90-Day Window"]
    C --> D["Ticket Evidence Extraction"]
    D --> E["Structured LLM Synthesis"]
    E --> F["Evidence Verification"]
    F --> G["QBR-Ready Account Brief"]
```

---

## 🧠 Engineering Decisions

| Engineering Decision           | Why It Matters                                        |
| ------------------------------ | ----------------------------------------------------- |
| Deterministic TF-IDF retrieval | Predictable retrieval for the supplied knowledge base |
| Structured LLM outputs         | Enforces predictable response contracts               |
| Pydantic validation            | Rejects malformed model responses                     |
| Deterministic fallback         | Supports reproducible execution without an API key    |
| Dataset-derived reference date | Makes the 90-day account window reproducible          |
| Evidence verification          | Prevents unsupported ticket and account-risk claims   |
| Untrusted-input handling       | Reduces prompt-injection risks                        |

**Core design principle:** Let the LLM handle probabilistic reasoning, while deterministic application logic handles retrieval, validation, and evidence verification wherever practical.

---

## 📊 Dataset

The project uses the synthetic starter dataset supplied for the Zycus task.

| Dataset Component           | Records |
| --------------------------- | ------: |
| Synthetic support tickets   |     500 |
| Synthetic account summaries |      50 |
| Knowledge-base documents    |       9 |

The knowledge base contains material across:

- Products
- Troubleshooting
- Billing
- Onboarding

No external or live customer data is used.

Some ticket records intentionally have no matching account record. The application handles these data gaps without inventing account information.

### Validate the dataset

```bash
python scripts/validate_dataset.py
```

---

## 🧰 Technology Stack

| Layer                | Technologies          |
| -------------------- | --------------------- |
| Programming Language | Python                |
| Backend Framework    | FastAPI               |
| User Interface       | Streamlit             |
| LLM Integration      | Groq API              |
| Retrieval            | TF-IDF                |
| Validation           | Pydantic              |
| Testing              | Pytest                |
| API Documentation    | OpenAPI / Swagger     |
| CI                   | GitHub Actions        |
| Data Format          | JSON                  |
| Configuration        | Environment Variables |

---

## 📂 Repository Structure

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
├── .gitignore
├── DATASET_NOTICE.md
├── DATA_SCHEMA.md
├── DESIGN_NOTE.md
├── LOOM_SCRIPT.md
├── PROMPT_CHANGELOG.md
├── SUBMISSION_CHECKLIST.md
├── eval_report.json
├── eval_report.md
└── requirements.txt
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
python -m pip install --upgrade pip

pip install -r requirements.txt
```

### 4. Configure environment variables

Create a local environment file:

```bash
cp .env.example .env
```

Add your Groq API key to `.env` if you want to enable the optional LLM-powered workflow.

```env
GROQ_API_KEY=your_groq_api_key
```

Never commit `.env` files or API credentials.

**Without an API key:** The application supports deterministic fallback behaviour, allowing reproducible execution and testing without external LLM calls.

**With an API key:** The workflows use structured LLM processing with temperature 0 and a fixed seed where supported.

### 5. Validate the dataset

```bash
python scripts/validate_dataset.py
```

---

## 🔌 API & Application Workflows

### Workflow 1 — Intelligent Ticket Triage

**API endpoint:** `POST /triage`

Example request:

```json
{
  "subject": "SSO login keeps failing",
  "body": "Several users cannot authenticate after an SSO configuration change.",
  "product": "SecureVault"
}
```

The API accepts `subject`, `body`, and optional `product` or `ticket_id` fields.

The resulting triage includes:

- Product area.
- Issue category.
- P1–P4 urgency and reasoning.
- Knowledge-base match and score.
- Responder team.
- Churn-risk signal.
- Grounded first-response draft.
- Prompt and backend metadata.

**Direct Python invocation:**

```python
from src.task1_triage import triage_ticket
import json

ticket = {
    "subject": "SSO login keeps failing",
    "body": "Several users cannot authenticate after an SSO configuration change.",
    "product": "SecureVault"
}

result = triage_ticket(ticket)

print(json.dumps(result, indent=2))
```

### Workflow 2 — TAM Account Health

**API endpoint:** `GET /account-brief/{account_id}`

Example:

```http
GET /account-brief/ACC-3336
```

**Direct Python invocation:**

```python
from src.task2_tam_summary import summarize_account
import json

result = summarize_account("ACC-3336")

print(json.dumps(result, indent=2))
```

The account brief contains:

1. A 3–5 sentence executive summary.
2. Open risks and flagged issues.
3. Evidence-backed ticket flags.
4. Recommended TAM talking points.

Every returned ticket flag is checked against the original source ticket before it is returned.

### Run the API

```bash
uvicorn src.app:app --reload
```

The API documentation is available at:

- Swagger UI: `http://127.0.0.1:8000/docs`
- ReDoc: `http://127.0.0.1:8000/redoc`

### Launch the Streamlit interface

```bash
streamlit run src/streamlit_app.py
```

---

## 🧪 Evaluation & Testing

Reliability is a central part of the implementation.

The repository includes an evaluation harness covering both workflows.

### Run automated tests

```bash
pytest -q
```

### Run the evaluation harness

```bash
python -m src.eval_harness
```

### Evaluation coverage

| Workflow                  | Evaluation Cases |
| ------------------------- | ---------------: |
| Intelligent Ticket Triage |                8 |
| TAM Account Health        |                8 |
| **Total**                 |           **16** |

The evaluation suite includes:

- Adversarial inputs.
- Real supplied dataset records.
- Deterministic-output checks.
- Evidence verification.
- Fallback behaviour.

The harness generates:

```text
eval_report.json
eval_report.md
```

The supplied ticket labels are treated as evaluation metadata, not injected into the inference input.

---

## 🔐 Security & Data Handling

The application incorporates several security-conscious design choices:

- `.env` is ignored by Git.
- Credentials are not stored in source code.
- Ticket text is treated as untrusted input.
- Obvious email and phone patterns are redacted before optional external LLM calls.
- Only account and ticket fields required for synthesis are sent through the LLM path.
- Pydantic schemas validate structured model outputs.
- Evidence verification checks returned ticket references against original source records.

For production deployment, additional controls should include approved enterprise LLM endpoints, least-privilege access, encryption, audit logging, and defined data-retention policies.

---

## 📈 Failure Modes & Scalability

### Key failure modes

| Potential Failure                  | Mitigation                                   |
| ---------------------------------- | -------------------------------------------- |
| Incorrect LLM classification       | Structured schemas and deterministic signals |
| Incorrect knowledge-base retrieval | Deterministic retrieval and evaluation       |
| Unsupported account-risk claims    | Source-backed evidence verification          |
| LLM provider unavailable           | Deterministic fallback                       |
| Incomplete account information     | Explicit handling of missing records         |

### Scaling considerations

At 10× data volume, likely pressure points include:

- In-memory JSON access.
- Retrieval and index caching.
- Concurrent LLM requests.
- Provider rate limits.
- Model latency and cost.

Potential production improvements include an indexed datastore, persistent knowledge-base indexing, bounded concurrency, and monitoring for latency, retrieval quality, and fallback rates.

For deeper technical analysis, see [`DESIGN_NOTE.md`](DESIGN_NOTE.md).

---

## 🖥️ Screenshots & Demonstration

Recommended screenshots from the actual running application:

| Screenshot          | What It Demonstrates               |
| ------------------- | ---------------------------------- |
| Streamlit Dashboard | Application interface              |
| Ticket Triage       | Classification and priority output |
| TAM Account Health  | Evidence-backed account summary    |
| Swagger UI          | API endpoints and request schemas  |
| Evaluation Report   | Automated evaluation results       |

Suggested asset structure:

```text
assets/
└── screenshots/
    ├── dashboard.png
    ├── ticket-triage.png
    ├── tam-account-health.png
    ├── swagger-api.png
    └── evaluation-report.png
```

Add screenshots from the actual application once captured.

---

## 📚 Engineering Documentation

| File                      | Purpose                                             |
| ------------------------- | --------------------------------------------------- |
| `DESIGN_NOTE.md`          | Architecture, failure modes, trade-offs and scaling |
| `DATA_SCHEMA.md`          | Dataset structure and field definitions             |
| `DATASET_NOTICE.md`       | Dataset usage notice                                |
| `PROMPT_CHANGELOG.md`     | Prompt evolution and changes                        |
| `SUBMISSION_CHECKLIST.md` | Submission validation                               |
| `LOOM_SCRIPT.md`          | Demonstration walkthrough                           |
| `eval_report.md`          | Evaluation results                                  |

---

## 🔮 Future Improvements

Potential extensions:

- [ ] Persistent storage for ticket and account records.
- [ ] Cached knowledge-base indexing.
- [ ] Expanded retrieval evaluation.
- [ ] Retrieval-quality monitoring.
- [ ] LLM latency and fallback-rate dashboards.
- [ ] Expanded adversarial test coverage.
- [ ] Enterprise authentication and audit controls.
- [ ] Production-ready deployment and observability.

These are future enhancements, not claims about the current implementation.

---

## 👨‍💻 Author

**Lejose Prinith**

Python Backend Engineer | Applied AI Engineer

Interested in backend engineering, intelligent automation, LLM applications, and reliable software systems.

\<p align="center">   \<a href="[https://github.com/prinithlejose153-cmyk](https://github.com/prinithlejose153-cmyk)">     \<img src="[https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white](https://img.shields.io/badge/GitHub-181717?style=for-the-badge\&logo=github\&logoColor=white)" />   \</a>   \<a href="[https://linkedin.com/in/lejose-prinith](https://linkedin.com/in/lejose-prinith)">     \<img src="[https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white](https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge\&logo=linkedin\&logoColor=white)" />   \</a>   \<a href="mailto\:prinithlejose.153\@gmail.com">     \<img src="[https://img.shields.io/badge/Email-EA4335?style=for-the-badge&logo=gmail&logoColor=white](https://img.shields.io/badge/Email-EA4335?style=for-the-badge\&logo=gmail\&logoColor=white)" />   \</a> \</p>

---

\<p align="center">
&#x20; \<b>Build intelligent systems. Ground decisions in evidence. Engineer for reliability.\</b>
\</p>
