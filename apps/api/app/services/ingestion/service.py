from __future__ import annotations

from app.schemas.domain import DocumentParagraph, RegulatoryDocument
from app.services.fixture_loader import load_fixture


def load_document(document_id: str) -> tuple[RegulatoryDocument, list[DocumentParagraph]]:
    raw = load_fixture("circulars", "rbi_fraud_reporting_2026.json")
    if raw["id"] != document_id:
        raise ValueError(f"Unknown document_id: {document_id}")

    document = RegulatoryDocument(
        id=raw["id"],
        title=raw["title"],
        doc_type=raw["doc_type"],
        issued_at=raw["issued_at"],
        source=raw["source"],
        summary=raw["summary"],
        document_text=raw["document_text"],
    )
    paragraphs = [DocumentParagraph(**paragraph) for paragraph in raw["paragraphs"]]
    return document, paragraphs

