"""Thin Streamlit UI for the Zycus Support AI solution."""

from __future__ import annotations

import sys
from pathlib import Path

import streamlit as st

# Ensure the repository root is importable when Streamlit executes
# this file directly from the src/ directory.
ROOT_DIR = Path(__file__).resolve().parents[1]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from src.task1_triage import triage_ticket
from src.task2_tam_summary import summarize_account


st.set_page_config(
    page_title="Zycus Support AI",
    page_icon="🤖",
    layout="wide",
)

st.title("Zycus Support AI")
st.caption("AI-assisted support triage and TAM account health")


tab1, tab2 = st.tabs([
    "🎫 Ticket Triage",
    "🏢 Account Health",
])


# -------------------------------------------------------------------
# Task 1 — Ticket Triage
# -------------------------------------------------------------------
with tab1:
    st.header("Intelligent Ticket Triage")

    ticket_id = st.text_input(
        "Ticket ID",
        placeholder="Optional — e.g. TKT-10072",
    )

    product = st.text_input(
        "Product",
        placeholder="Optional — e.g. SecureVault",
    )

    subject = st.text_input(
        "Subject",
        placeholder="e.g. SSO login keeps failing",
    )

    body = st.text_area(
        "Ticket Description",
        placeholder="Describe the customer's issue...",
        height=180,
    )

    if st.button("Run Triage", type="primary"):
        if not subject.strip() and not body.strip():
            st.error("Please provide a subject or ticket description.")
        else:
            ticket = {
                "ticket_id": ticket_id.strip() or "UNKNOWN",
                "subject": subject,
                "body": body,
                "product": product.strip() or None,
            }

            try:
                result = triage_ticket(ticket)

                st.success("Ticket triaged successfully.")

                col1, col2, col3 = st.columns(3)

                with col1:
                    st.metric("Urgency", result["urgency"])

                with col2:
                    st.metric("Product Area", result["product_area"])

                with col3:
                    st.metric("Issue Category", result["issue_category"])

                st.subheader("Routing")
                st.write(
                    f"**Recommended Team:** "
                    f"{result['recommended_team']}"
                )

                st.write(
                    f"**Churn Risk Flagged:** "
                    f"{result['churn_risk_flagged']}"
                )

                st.subheader("Urgency Reason")
                st.info(result["urgency_reason"])

                st.subheader("Knowledge Base Match")
                st.write(
                    f"**Document:** "
                    f"{result['matched_kb_doc'] or 'None'}"
                )
                st.write(
                    f"**Match Score:** "
                    f"{result['kb_match_score']:.2f}"
                )

                st.subheader("Draft First Response")
                st.text_area(
                    "Response",
                    value=result["draft_response"],
                    height=180,
                    label_visibility="collapsed",
                )

                with st.expander("Technical Metadata"):
                    st.json({
                        "ticket_id": result["ticket_id"],
                        "prompt_version": result["prompt_version"],
                        "llm_backend": result["llm_backend"],
                    })

            except ValueError as exc:
                st.error(str(exc))


# -------------------------------------------------------------------
# Task 2 — TAM Account Health
# -------------------------------------------------------------------
with tab2:
    st.header("TAM Account Health")

    account_id = st.text_input(
        "Account ID",
        placeholder="e.g. ACC-3336",
    )

    if st.button("Generate Account Brief", type="primary"):
        if not account_id.strip():
            st.error("Please provide an account ID.")
        else:
            try:
                result = summarize_account(account_id.strip())

                st.success("Account brief generated successfully.")

                st.subheader(result["account_name"])

                st.write(
                    f"**Account ID:** {result['account_id']}"
                )

                st.subheader("Executive Summary")
                st.write(result["executive_summary"])

                st.subheader("Open Risks")

                for risk in result["open_risks"]:
                    st.warning(risk)

                st.subheader("Flagged Tickets")

                if result["flagged_tickets"]:
                    for ticket in result["flagged_tickets"]:
                        with st.container(border=True):
                            st.write(
                                f"**Ticket:** {ticket['ticket_id']}"
                            )
                            st.write(
                                f"**Reason:** {ticket['reason']}"
                            )
                            st.write(
                                f"**Evidence:** "
                                f"“{ticket['quote']}”"
                            )
                else:
                    st.success("No tickets were flagged.")

                st.subheader("Recommended TAM Talking Points")

                for point in result["recommended_talking_points"]:
                    st.write(f"• {point}")

                with st.expander("Technical Metadata"):
                    st.json({
                        "prompt_version": result["prompt_version"],
                        "llm_backend": result["llm_backend"],
                    })

            except ValueError as exc:
                st.error(str(exc))