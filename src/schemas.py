"""Strict output schemas for the Zycus Support AI solution."""
from __future__ import annotations
from typing import Literal
from pydantic import BaseModel, Field, ConfigDict

Urgency = Literal["P1", "P2", "P3", "P4"]

class TriageOutput(BaseModel):
    model_config = ConfigDict(extra="forbid")
    ticket_id: str
    product_area: str = Field(min_length=1)
    issue_category: Literal["Bug", "Feature Request", "How-To", "Performance", "Billing", "Integration", "Onboarding", "Data Loss", "Needs Human Triage"]
    urgency: Urgency
    urgency_reason: str = Field(min_length=1)
    matched_kb_doc: str | None = None
    kb_match_score: float = Field(ge=0.0, le=1.0)
    recommended_team: str = Field(min_length=1)
    churn_risk_flagged: bool
    draft_response: str = Field(min_length=1)
    prompt_version: str
    llm_backend: str

class FlaggedTicket(BaseModel):
    model_config = ConfigDict(extra="forbid")
    ticket_id: str
    reason: str = Field(min_length=1)
    quote: str = Field(min_length=1)

class AccountBrief(BaseModel):
    model_config = ConfigDict(extra="forbid")
    account_id: str
    account_name: str
    executive_summary: str = Field(min_length=1)
    open_risks: list[str] = Field(min_length=1)
    flagged_tickets: list[FlaggedTicket]
    recommended_talking_points: list[str] = Field(min_length=1)
    prompt_version: str
    llm_backend: str
