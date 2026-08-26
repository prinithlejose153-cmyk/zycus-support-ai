# Dataset provenance

The repository uses the starter dataset supplied in the Zycus assignment Drive package.

- `data/tickets.json`: 500 synthetic support tickets
- `data/accounts.json`: 50 synthetic customer account summaries
- `knowledge-base/`: 9 supplied Markdown knowledge-base documents
- `DATA_SCHEMA.md` from the starter package documents the fields and intentional account-join gaps.

The application does not generate, scrape, augment, or import external customer data. `scripts/validate_dataset.py` checks the expected record/document counts without modifying the files.
