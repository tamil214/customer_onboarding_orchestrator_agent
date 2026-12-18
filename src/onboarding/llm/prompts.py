"""Prompt construction for Customer Onboarding LLM calls.

Prompts now live in the versioned ``onboarding.prompts`` library; this
module keeps the historical import path working.
"""

from onboarding.models import Ticket
from onboarding.prompts.ticket_summary import ticket_summary_prompt as _render


def ticket_summary_prompt(ticket: Ticket) -> str:
    """Build the prompt used to summarize a support ticket."""
    return _render(ticket)
