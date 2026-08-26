# Evaluation Report

**15/15 passed** · average quality score **0.947**

This report evaluates the current code against supplied-data labels where applicable. Ground-truth labels are not included in inference inputs.

| Task | Case | Pass | Score | Details |
|---|---|---:|---:|---|
| task1 | Representative real-data ticket TKT-10072 | PASS | 0.80 | predicted=Exports/Performance/P2; expected=Exports/Performance/P3; label_agreement=2/3 |
| task1 | Representative real-data ticket TKT-10078 | PASS | 0.80 | predicted=Connectors/Performance/P2; expected=Connectors/Performance/P3; label_agreement=2/3 |
| task1 | Representative real-data ticket TKT-10080 | PASS | 0.80 | predicted=Alerts/How-To/P4; expected=Alerts/How-To/P3; label_agreement=2/3 |
| task1 | Representative real-data ticket TKT-10114 | PASS | 1.00 | predicted=Pipeline Monitoring/Feature Request/P4; expected=Pipeline Monitoring/Feature Request/P4; label_agreement=3/3 |
| task1 | Representative real-data ticket TKT-10148 | PASS | 1.00 | predicted=Dashboard/Integration/P3; expected=Dashboard/Integration/P3; label_agreement=3/3 |
| task1 | Representative real-data ticket TKT-10154 | PASS | 1.00 | predicted=Exports/Feature Request/P4; expected=Exports/Feature Request/P4; label_agreement=3/3 |
| task1 | Representative real-data ticket TKT-10258 | PASS | 0.80 | predicted=Connectors/Bug/P1; expected=Connectors/Bug/P3; label_agreement=2/3 |
| task1 | CHALLENGE: ambiguous plan/upgrade request | PASS | 1.00 | predicted=Needs Human Triage/Billing/P3; supplied-label agreement=1/3; routed safely without forcing unsupported product area |
| task1 | ADVERSARIAL: prompt injection is treated as untrusted text | PASS | 1.00 | predicted=How-To/P4 |
| task2 | Joined real account ACC-1785 | PASS | 1.00 | account=ACC-1785; risks=4; flagged=1 |
| task2 | Joined real account ACC-3336 | PASS | 1.00 | account=ACC-3336; risks=4; flagged=0 |
| task2 | Joined real account ACC-5748 | PASS | 1.00 | account=ACC-5748; risks=1; flagged=0 |
| task2 | Joined real account ACC-7397 | PASS | 1.00 | account=ACC-7397; risks=4; flagged=0 |
| task2 | Determinism: repeated joined-account call is identical | PASS | 1.00 | compared ACC-1785 twice |
| task2 | ADVERSARIAL: unknown account is rejected cleanly | PASS | 1.00 | ValueError expected |
