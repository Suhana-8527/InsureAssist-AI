
from app.nlp import classify_intent, extract_entities

test_queries = [
    "How can I check my claim status?",
    "How can I pay my premium?",
    "Show my policy details POL-123456",
    "I want to renew my policy",
    "What documents are needed for a claim?"
]

expected_intents = [
    "claim_status",
    "premium",
    "policy_details",
    "renewal",
    "documents"
]

for query, expected in zip(test_queries, expected_intents):

    actual = classify_intent(query)
    entities = extract_entities(query)

    status = "PASS" if actual == expected else "FAIL"

    print("\nQuery:", query)
    print("Expected:", expected)
    print("Actual:", actual)
    print("Entities:", entities)
    print("Result:", status)
