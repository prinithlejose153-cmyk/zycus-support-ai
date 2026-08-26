# Final Submission Checklist

## Core requirements
- [x] Official Zycus starter dataset integrated: 500 tickets, 50 accounts, 9 KB docs
- [x] Task 1 implemented with structured LLM path + deterministic fallback
- [x] Task 2 implemented with deterministic 90-day window + LLM synthesis path
- [x] Task 3 implemented with 5+ cases per task, scoring and adversarial cases
- [x] Task 4 design note
- [x] Strict structured output validation
- [x] Evidence quote verification
- [x] Prompt-injection defense
- [x] Thin Streamlit UI
- [x] CI workflow
- [x] Prompt versioning

## Final validation still required
- [ ] `python scripts/validate_dataset.py`
- [ ] `pytest -q`
- [ ] `python -m src.eval_harness`
- [ ] Inspect generated `eval_report.json` and `eval_report.md`
- [ ] Start FastAPI and exercise `/health`, `/triage`, `/account-brief/{account_id}`
- [ ] Start Streamlit and exercise both tabs
- [ ] Clean-install test in a fresh virtual environment
- [ ] Repository secret scan
- [ ] Git status review; remove caches/IDE files
- [ ] Push final repository to GitHub
- [ ] Record final Loom walkthrough
- [ ] Test GitHub URL and Loom URL
- [ ] Submit
