"""Versioned prompt: ticket summarization (structured JSON output)."""

import json

from onboarding.llm.schemas import TicketSummary
from onboarding.models import Ticket
from onboarding.prompts.base import Prompt, register

TICKET_SUMMARY_V1 = register(
    Prompt(
        id="ticket_summary",
        version="1.0.0",
        description="Summarize a customer record into the TicketSummary schema.",
        template="""Summarize the following customer record for Customer Onboarding.

Return ONLY a JSON object that conforms to this schema:
{schema}

Rules:
- severity must be one of: low, medium, high, critical.
- category must be a short lowercase label such as "onboarding" or "handoff".
- entities must be a list of named things mentioned in the ticket.
- summary must be one concise paragraph.

Customer record:
ID: {ticket_id}
Title: {title}
Requester: {requester}
Priority: {priority}
Status: {status}
Description:
{description}
""",
    )
)


def ticket_summary_prompt(ticket: Ticket) -> str:
    """Render the ticket_summary prompt for a Ticket model."""
    schema = json.dumps(TicketSummary.model_json_schema(), indent=2)
    return TICKET_SUMMARY_V1.render(
        schema=schema,
        ticket_id=ticket.id,
        title=ticket.title,
        requester=ticket.requester,
        priority=ticket.priority.value,
        status=ticket.status.value,
        description=ticket.description,
    )
