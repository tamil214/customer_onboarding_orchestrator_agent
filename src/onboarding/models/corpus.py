"""Normalized corpus: the single schema all sources merge into."""

from pydantic import BaseModel, Field

from onboarding.models.document import Document
from onboarding.models.ticket import Ticket


class Corpus(BaseModel):
    """The clean, validated collection Customer Onboarding reasons over."""

    documents: list[Document] = Field(default_factory=list)
    tickets: list[Ticket] = Field(default_factory=list)
