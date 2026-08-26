# Design Note — Production AI for Support and TAM Teams

## Failure modes

**1. Incorrect LLM classification.** A model can misread ambiguous wording, multilingual text, or conflicting impact signals. Detection comes from structured-output validation, acceptance tests covering clear and adversarial tickets, and a low-confidence/human-review path for production. Mitigation is to keep deterministic evidence and business rules as guardrails and never let the model invent a KB document or responder team.

**2. Incorrect knowledge-base retrieval.** Lightweight TF-IDF retrieval can surface a topically similar but incorrect document. Detection comes from a similarity threshold and evaluation cases that verify known-issue matches. Mitigation is to return no match below the threshold, expose the retrieval score, and use the LLM only to verify relevance against the retrieved content rather than asking it to invent troubleshooting facts.

**3. Unsupported account-risk claims.** A synthesis model could invent a risk or quote. Detection is deterministic evidence extraction followed by a hard verification that every returned quote occurs verbatim in the source ticket. Mitigation is to discard any model-generated flagged item whose ticket ID or quote does not match verified evidence.

## Latency vs quality

The concrete trade-off is using lightweight deterministic retrieval rather than a heavyweight vector database for the small supplied Markdown KB. This keeps local retrieval fast, simple and reproducible while still providing useful grounding. If latency became the hard constraint, I would cache the KB index, reduce retrieval candidates, use a smaller model for structured classification, set strict model timeouts and return the deterministic fallback when the model exceeds the latency budget. Non-critical narrative synthesis could also be moved to an asynchronous path.

## Data sensitivity

Support tickets and account records can contain PII or commercially sensitive information. The optional external-LLM path therefore redacts obvious email and phone patterns and excludes unnecessary reporter fields from the TAM prompt. Credentials are supplied only through environment variables and are excluded from Git. In production I would use an approved enterprise model endpoint with contractual data-handling controls, encryption, least-privilege access, audit logging and a defined retention policy. The model should receive only the minimum data required for the requested task.

## Scaling

At 10× ticket volume, the first limitation is the current in-memory JSON data access and repeated local retrieval/index assumptions. A production implementation would move tickets and accounts into an indexed datastore keyed by account ID and creation date, cache the KB index, and add bounded concurrency/queueing around LLM calls. Provider rate limits and model cost would become the next operational constraints. Observability should track latency, model failures, retrieval scores, fallback rates and evaluation quality so scaling does not silently degrade answer quality.


A further production control would be a calibrated confidence signal for triage. The system should not silently convert uncertainty into a confident P1–P4 decision; low-confidence or conflicting cases should be routed to a human queue. Evaluation should therefore monitor not only aggregate pass rate but also false-positive P1 rates, unsupported KB matches, quote-verification failures, fallback frequency and model latency. Prompt versions should be tied to evaluation results so a change can be rolled back when quality regresses. For account health, the evidence layer should remain deterministic even if the synthesis model changes. This separation makes model upgrades safer: the model can improve wording and prioritization of verified facts without becoming the system of record for customer evidence.