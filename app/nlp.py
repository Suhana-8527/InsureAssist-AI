
import re

INTENT_KEYWORDS = {
    "claim_status": [
        "claim status",
        "claim tracking",
        "track my claim",
        "check my claim",
        "claim"
    ],
    "premium": [
        "premium payment",
        "pay my premium",
        "premium",
        "payment",
        "pay",
        "installment"
    ],
    "policy_details": [
        "policy details",
        "show my policy",
        "policy information",
        "coverage",
        "policy"
    ],
    "renewal": [
        "renew my policy",
        "policy renewal",
        "renewal",
        "renew",
        "expiry"
    ],
    "cancellation": [
        "cancel my policy",
        "policy cancellation",
        "cancellation",
        "cancel"
    ],
    "documents": [
        "claim documents",
        "required documents",
        "documents needed",
        "documents",
        "document",
        "paperwork"
    ]
}


def classify_intent(text: str) -> str:
    text = text.lower()
    matches = []

    for intent, keywords in INTENT_KEYWORDS.items():
        for keyword in keywords:
            pattern = r"(?<!\w)" + re.escape(keyword) + r"(?!\w)"

            if re.search(pattern, text):
                matches.append((len(keyword), intent))

    if matches:
        return max(matches, key=lambda item: item[0])[1]

    return "general"


def extract_entities(text: str) -> dict:
    policy_match = re.search(
        r"\b(?:POL|INS|POLICY)[- ]?\d{4,12}\b",
        text,
        re.IGNORECASE
    )

    return {
        "policy_number": (
            policy_match.group(0).upper()
            if policy_match else None
        )
    }
