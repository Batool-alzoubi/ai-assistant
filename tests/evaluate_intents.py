
import json
from src.classifier import classify_message

with open("tests/intents_eval.json", "r", encoding="utf-8") as file:
    test_cases = json.load(file)

correct = 0
total = len(test_cases)

for index, test in enumerate(test_cases, 1):
    result = classify_message(test["message"], version="v2")

    expected = set(test["expected_intents"])
    actual = set(result["intents"])

    passed = expected == actual

    if passed:
        correct += 1

    print(f"\nTest {index}: {'PASS' if passed else 'FAIL'}")
    print("Message:", test["message"])
    print("Expected:", expected)
    print("Actual:", actual)

accuracy = (correct / total) * 100

print("\n========== EVALUATION SUMMARY ==========")
print("Total tests:", total)
print("Correct:", correct)
print("Failed:", total - correct)
print(f"Accuracy: {accuracy:.2f}%")
