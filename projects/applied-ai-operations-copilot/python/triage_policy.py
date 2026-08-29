"""Deterministic routing controls for an operations copilot demonstration."""

from __future__ import annotations


HIGH_RISK_TERMS = {"refund", "credit", "payment", "card", "legal", "regulatory", "safety"}
RESTRICTED_DATA_TERMS = {"card", "bank", "social security", "password"}


def route_request(request_text: str, retrieval_confidence: float) -> str:
    """Return the allowed handling path; no external action is ever authorized."""
    normalized = request_text.lower()
    if any(term in normalized for term in RESTRICTED_DATA_TERMS):
        return "restricted_data_route"
    if any(term in normalized for term in HIGH_RISK_TERMS):
        return "human_approval_required"
    if retrieval_confidence < 0.80:
        return "abstain_and_route"
    return "draft_with_review"


if __name__ == "__main__":
    examples = [
        ("A delivery arrived late. What policy applies?", 0.91),
        ("Can I issue a refund?", 0.98),
        ("Change the customer's card", 0.99),
        ("What should I do?", 0.42),
    ]
    for text, confidence in examples:
        print(f"{route_request(text, confidence)}: {text}")
