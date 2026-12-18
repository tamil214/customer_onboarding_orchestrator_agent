"""Tests for the CB-06 onboarding domain report."""

from onboarding.domain import build_report
from onboarding.models import Corpus, Document, Ticket, TicketPriority


def test_build_report_creates_onboarding_report() -> None:
    corpus = Corpus(
        documents=[
            Document(
                id="D1",
                title="Onboarding Checklist",
                source_uri="file:///checklist.md",
                content="Audit trail required.",
            ),
        ],
        tickets=[
            Ticket(
                id="T1",
                title="Handoff to success",
                requester="csm@x.com",
                description="customer success handoff",
            ),
            Ticket(
                id="T2",
                title="Missing sponsor risk",
                requester="csm@x.com",
                priority=TicketPriority.HIGH,
                description="stakeholder risk",
            ),
            Ticket(
                id="T3",
                title="Approval gate",
                requester="ops@x.com",
                description="provisioning approval",
            ),
        ],
    )
    report = build_report(corpus)
    assert report["product"] == "Customer Onboarding Orchestrator"
    assert report["checklist_documents"]
    assert report["handoffs"]
    assert report["risks"]
    assert report["approval_gates"]
    assert report["orchestration_steps"]
