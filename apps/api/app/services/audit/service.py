from __future__ import annotations

import hashlib
from datetime import datetime, timezone
from pathlib import Path
from uuid import uuid4

from app.core.config import settings
from app.schemas.domain import AuditPackage, ComplianceCheck, EvidenceArtifact, Obligation, RegulatoryDocument
from app.services.fixture_loader import load_fixture


def _hash_text(value: str) -> str:
    return hashlib.sha256(value.encode("utf-8")).hexdigest()


def _build_merkle_root(hashes: list[str]) -> str:
    level = hashes[:]
    if not level:
        return _hash_text("empty")
    while len(level) > 1:
        if len(level) % 2 == 1:
            level.append(level[-1])
        next_level = []
        for index in range(0, len(level), 2):
            next_level.append(_hash_text(level[index] + level[index + 1]))
        level = next_level
    return level[0]


def build_audit_package(document: RegulatoryDocument, obligations: list[Obligation], checks: list[ComplianceCheck]) -> AuditPackage:
    raw = load_fixture("evidence", "fraud_reporting_evidence.json")
    evidence = [EvidenceArtifact(**item) for item in raw["evidence"]]
    evidence_hashes = [_hash_text(f"{item.id}:{item.content}") for item in evidence]
    merkle_root = _build_merkle_root(evidence_hashes)

    narrative = (
        f"In response to {document.title}, Saṁvṛtti extracted {len(obligations)} obligations, "
        f"generated targeted remediation tasks, and identified {sum(1 for item in checks if item.status == 'non_compliant')} "
        "high-severity compliance gap requiring immediate threshold correction. Supporting evidence includes system alerts, "
        "executive approval, and regional training artifacts."
    )
    chain_hash = _hash_text(document.id + merkle_root + narrative)

    package_id = f"audit_{uuid4().hex[:10]}"
    html_path = Path(settings.audit_output_dir, f"{package_id}.html")
    html_path.write_text(
        f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <title>Saṁvṛtti Audit Package</title>
  <style>
    body {{ font-family: Arial, sans-serif; margin: 40px; color: #14213d; }}
    h1, h2 {{ color: #0b3d91; }}
    .pill {{ display: inline-block; padding: 6px 10px; background: #e8f1ff; border-radius: 999px; margin-right: 8px; }}
    .box {{ border: 1px solid #d0d7e2; padding: 16px; margin: 16px 0; border-radius: 12px; }}
  </style>
</head>
<body>
  <h1>Audit Package: {document.title}</h1>
  <p><span class="pill">Integrity Ready</span><span class="pill">Generated {datetime.now(timezone.utc).isoformat()}</span></p>
  <div class="box">
    <h2>Executive Narrative</h2>
    <p>{narrative}</p>
  </div>
  <div class="box">
    <h2>Merkle Root</h2>
    <code>{merkle_root}</code>
  </div>
  <div class="box">
    <h2>Chain Hash</h2>
    <code>{chain_hash}</code>
  </div>
</body>
</html>""",
        encoding="utf-8",
    )

    return AuditPackage(
        id=package_id,
        document_id=document.id,
        generated_at=datetime.now(timezone.utc),
        narrative=narrative,
        evidence_ids=[item.id for item in evidence],
        merkle_root=merkle_root,
        chain_hash=chain_hash,
        html_path=str(html_path),
    )

