"""Retrieval-augmented generation over the Customer Onboarding corpus.

Chunking, embedding, vector storage (Chroma), and the retrieve-augment-
generate loop behind ``POST /ask``.
"""

from onboarding.rag.chunking import Chunk, chunk_corpus, chunk_document
from onboarding.rag.pipeline import AskResult, RAGPipeline
from onboarding.rag.store import SearchResult, VectorStore

__all__ = [
    "AskResult",
    "Chunk",
    "RAGPipeline",
    "SearchResult",
    "VectorStore",
    "chunk_corpus",
    "chunk_document",
]
