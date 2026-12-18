"""Domain report for the Customer Onboarding Orchestrator brief (CB-06)."""

import re
from typing import Any

from onboarding.models import Corpus

_CHECKLIST_RE = re.compile(
    r"\b(checklist|onboarding|handoff|training|success|account|go-live)\b", re.I
)
_RISK_RE = re.compile(r"\b(risk|blocker|delay|missing|sponsor|stakeholder)\b", re.I)
_APPROVAL_RE = re.compile(r"\b(approval|approve|gate|provisioning)\b", re.I)
_AUDIT_RE = re.compile(r"\b(audit|trail|log|evidence)\b", re.I)


def _matches(text: str, pattern: re.Pattern[str]) -> list[str]:
    return sorted({m.group(0).lower() for m in pattern.finditer(text)})


def build_report(corpus: Corpus) -> dict[str, Any]:
    """Build an onboarding orchestration report with auditability."""
    checklist_docs = [
        {"id": d.id, "title": d.title}
        for d in corpus.documents
        if _CHECKLIST_RE.search(d.title + " " + d.content[:400])
    ]
    audit_docs = [d["id"] for d in checklist_docs if _AUDIT_RE.search(d["title"])]

    handoffs = []
    risks = []
    approvals = []
    for ticket in corpus.tickets:
        text = f"{ticket.title} {ticket.description}"
        item = {"id": ticket.id, "title": ticket.title, "status": ticket.status.value}
        if _CHECKLIST_RE.search(text) and "handoff" in text.lower():
            handoffs.append(item)
        if _RISK_RE.search(text):
            risks.append({**item, "signals": _matches(text, _RISK_RE)})
        if _APPROVAL_RE.search(text):
            approvals.append({**item, "signals": _matches(text, _APPROVAL_RE)})

    return {
        "product": "Customer Onboarding Orchestrator",
        "document_count": len(corpus.documents),
        "ticket_count": len(corpus.tickets),
        "checklist_documents": checklist_docs,
        "audit_trail_documents": audit_docs,
        "handoffs": handoffs,
        "risks": risks,
        "approval_gates": approvals,
        "orchestration_steps": [
            "Complete onboarding checklist",
            "Align stakeholders and confirm sponsor",
            "Provision account and integrations",
            "Run required training",
            "Request approval before go-live",
            "Hand off to customer success with audit trail",
        ],
    }
