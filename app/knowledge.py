
import json
from pathlib import Path
from difflib import SequenceMatcher

FAQ_PATH = (
    Path(__file__).resolve().parent.parent
    / "data"
    / "faqs.json"
)


def load_faqs():
    with open(FAQ_PATH, "r", encoding="utf-8") as file:
        return json.load(file)


def retrieve_answer(intent: str, query: str) -> str:

    faqs = load_faqs()

    matching = [
        faq for faq in faqs
        if faq["category"] == intent
    ]

    if not matching:
        return (
            "Sorry, I could not find relevant information. "
            "Please contact our customer support team."
        )

    best_match = max(
        matching,
        key=lambda faq: SequenceMatcher(
            None,
            query.lower(),
            faq["question"].lower()
        ).ratio()
    )

    return best_match["answer"]

