from __future__ import annotations

from app.schemas.domain import DocumentParagraph, Obligation, ObligationProvenance


def extract_obligations(paragraphs: list[DocumentParagraph], use_cached_extraction: bool = False) -> list[Obligation]:
    # Demo-safe extraction. This is intentionally deterministic, but the service
    # boundary is ready for live LLM substitution without changing the workflow.
    obligation_map = {
        "p1": Obligation(
            id="obl_report_threshold",
            title="4-hour RBI fraud reporting",
            actor="Compliance",
            action="Report fraudulent digital transactions above INR 1 crore to RBI within 4 hours of detection.",
            deadline="Within 4 hours of detection",
            condition="Applies to fraudulent digital transactions exceeding INR 1 crore.",
            confidence=0.97 if not use_cached_extraction else 0.93,
            provenance=ObligationProvenance(
                paragraph_id="p1",
                source_quote=paragraphs[0].text,
                explanation="The paragraph uses mandatory language and defines both threshold and deadline."
            ),
        ),
        "p2": Obligation(
            id="obl_policy_update",
            title="Update fraud monitoring policy",
            actor="Risk Management",
            action="Update Fraud Monitoring Policy and operating procedures.",
            deadline="Within 7 calendar days",
            condition="Triggered by circular issuance.",
            confidence=0.95,
            provenance=ObligationProvenance(
                paragraph_id="p2",
                source_quote=paragraphs[1].text,
                explanation="The paragraph explicitly mandates a policy update within a concrete deadline."
            ),
        ),
        "p3": Obligation(
            id="obl_alignment",
            title="Align monitoring teams",
            actor="IT & Cybersecurity",
            action="Align SWIFT, RTGS/NEFT, and Core Banking monitoring teams to the revised workflow.",
            deadline="Immediate operational alignment",
            condition="Applies to threshold and reporting workflow updates.",
            confidence=0.9,
            provenance=ObligationProvenance(
                paragraph_id="p3",
                source_quote=paragraphs[2].text,
                explanation="This is a direct operational alignment requirement affecting named teams."
            ),
        ),
        "p4": Obligation(
            id="obl_training",
            title="Conduct targeted regional training",
            actor="Retail Banking Operations",
            action="Conduct targeted training for branch operations staff.",
            deadline="Within 15 days",
            condition="Applies to staff handling high-value transactions.",
            confidence=0.92,
            provenance=ObligationProvenance(
                paragraph_id="p4",
                source_quote=paragraphs[3].text,
                explanation="The paragraph explicitly assigns a time-bound training action."
            ),
        ),
        "p5": Obligation(
            id="obl_amendment",
            title="Amend threshold from INR 5 crore to INR 1 crore",
            actor="Compliance",
            action="Apply the amended RBI reporting threshold with immediate effect.",
            deadline="Immediate effect",
            condition="Amends circular RBI/2024-25/FMRD/12.",
            confidence=0.94,
            provenance=ObligationProvenance(
                paragraph_id="p5",
                source_quote=paragraphs[4].text,
                explanation="This paragraph explicitly amends the earlier threshold requirement."
            ),
        ),
        "p6": Obligation(
            id="obl_evidence_retention",
            title="Retain fraud reporting evidence",
            actor="Compliance",
            action="Preserve fraud reporting evidence for no less than 8 years.",
            deadline="Retain for 8 years",
            condition="Includes alerts, approvals, escalations, and submissions.",
            confidence=0.91,
            provenance=ObligationProvenance(
                paragraph_id="p6",
                source_quote=paragraphs[5].text,
                explanation="The evidence retention requirement is explicit and durable."
            ),
        ),
        "p7": Obligation(
            id="obl_controls",
            title="Implement suitable controls",
            actor="IT & Cybersecurity",
            action="Implement suitable technical and process controls to prevent delay in reporting.",
            deadline="As soon as practicable",
            condition="Ambiguous whether technical or process controls dominate.",
            confidence=0.65,
            status="review_required",
            provenance=ObligationProvenance(
                paragraph_id="p7",
                source_quote=paragraphs[6].text,
                explanation="The phrase 'suitable technical and process controls' is ambiguous and needs human review."
            ),
        ),
    }
    return list(obligation_map.values())

