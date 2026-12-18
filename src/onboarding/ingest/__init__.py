"""Ingestion pipeline: load heterogeneous sources into one clean corpus."""

from onboarding.ingest.pipeline import IngestReport, run_pipeline
from onboarding.ingest.quality import QualityIssue, check_corpus
from onboarding.ingest.settings import Settings
from onboarding.models import Corpus

__all__ = [
    "Corpus",
    "IngestReport",
    "QualityIssue",
    "Settings",
    "check_corpus",
    "run_pipeline",
]
