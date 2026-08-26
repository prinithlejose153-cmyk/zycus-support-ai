"""Validate the supplied Zycus starter dataset without modifying it."""
import json
from pathlib import Path
from datetime import datetime
ROOT=Path(__file__).resolve().parent.parent
T=ROOT/'data/tickets.json'; A=ROOT/'data/accounts.json'; KB=ROOT/'knowledge-base'
tickets=json.loads(T.read_text()); accounts=json.loads(A.read_text())
assert len(tickets)==500, f"Expected 500 tickets, got {len(tickets)}"
assert len(accounts)==50, f"Expected 50 accounts, got {len(accounts)}"
assert len(list(KB.rglob('*.md')))==9, "Expected 9 KB markdown files"
for t in tickets: datetime.fromisoformat(t['created_at'].replace('Z','+00:00'))
print(f"Dataset OK: {len(tickets)} tickets, {len(accounts)} accounts, {len(list(KB.rglob('*.md')))} KB docs")
