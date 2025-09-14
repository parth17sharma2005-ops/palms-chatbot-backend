# Test the demo detection function
from chat import detect_demo_request

test_messages = [
    "Can I get a demo?",
    "Show me how it works",
    "I want to try PALMS",
    "What are your features?",  # Should be False
    "How much does it cost?"    # Should be False
]

for msg in test_messages:
    result = detect_demo_request(msg)
    print(f"'{msg}' → Demo requested: {result}")