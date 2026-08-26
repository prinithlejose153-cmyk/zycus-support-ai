"""FastAPI entry point for Tasks 1 and 2."""
from __future__ import annotations

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from .task1_triage import triage_ticket
from .task2_tam_summary import summarize_account

app = FastAPI(title="Zycus Support AI", version="2.0.0")


class TicketIn(BaseModel):
    """Public API request model; category/urgency are never accepted as inputs."""
    ticket_id: str | None = None
    subject: str = ""
    body: str = ""
    reporter: str | None = None
    account_id: str | None = None
    product: str | None = None

    def has_content(self) -> bool:
        return bool(self.subject.strip() or self.body.strip())


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/triage")
def triage(ticket: TicketIn):
    if not ticket.has_content():
        raise HTTPException(status_code=422, detail="subject or body is required")
    try:
        return triage_ticket(ticket.model_dump())
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc


@app.get("/account-brief/{account_id}")
def account_brief(account_id: str):
    try:
        return summarize_account(account_id)
    except ValueError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc
