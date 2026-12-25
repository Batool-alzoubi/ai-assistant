import json
from src.classifier import classify_message


def evaluate(version):

    with open("tests/intents_eval.json", "r", encoding="utf-8") as file:
        test_cases = json.load(file)

    correct = 0
    failed = 0

    print(f"\n===== Evaluating {version.upper()} =====")

    for test in test_cases:

        message = test["message"]
        expected = set(test["expected_intents"])

        result = classify_message(message, version=version)

        if result is None:
            failed += 1
            continue

        actual = set(result["intents"])

        if actual == expected:
            correct += 1
            print(f"PASS: {message}")
        else:
            failed += 1
            print(f"FAIL: {message}")
            print("Expected:", expected)
            print("Actual:", actual)

    total = len(test_cases)
    accuracy = (correct / total) * 100 if total else 0

    print(f"\nTotal tests: {total}")
    print(f"Correct: {correct}")
    print(f"Failed: {failed}")
    print(f"Accuracy: {accuracy:.2f}%")

    return accuracy


if __name__ == "__main__":

    v1_accuracy = evaluate("v1")
    v2_accuracy = evaluate("v2")

    print("\n===== Comparison =====")
    print(f"V1 Accuracy: {v1_accuracy:.2f}%")
    print(f"V2 Accuracy: {v2_accuracy:.2f}%")