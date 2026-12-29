import json
from pathlib import Path
from tickets import tickets
from classifier import classify_ticket

RESULTS_DIR = Path(__file__).parent / "results"
RESULTS_DIR.mkdir(exist_ok=True)

def evaluate_method(method):
    results = []

    print(f"\nRunning {method.upper()} classification...")

    for ticket in tickets:
        print(f"Processing {ticket['id']}...")

        try:
            prediction = classify_ticket(ticket["message"], method)
        except Exception as error:
            print(f"API Error: {error}")
            prediction = None

        valid = (
            isinstance(prediction, dict)
            and prediction.get("category") in [
                "Billing", "Delivery", "Account Access", "Product Issue"
            ]
            and prediction.get("priority") in ["High", "Medium", "Low"]
            and prediction.get("assigned_team") in [
                "Finance Team", "Logistics Team",
                "Account Support", "Technical Team"
            ]
        )

        correct = (
            valid
            and prediction["category"] == ticket["category"]
            and prediction["priority"] == ticket["priority"]
            and prediction["assigned_team"] == ticket["assigned_team"]
        )

        results.append({
            "ticket_id": ticket["id"],
            "prediction": prediction,
            "valid_json": valid,
            "correct": correct
        })

    output_file = RESULTS_DIR / f"{method}_results.json"
    output_file.write_text(
        json.dumps(results, indent=4),
        encoding="utf-8"
    )

    valid_count = sum(item["valid_json"] for item in results)
    correct_count = sum(item["correct"] for item in results)

    print(f"\n{method.upper()} RESULTS")
    print(f"Valid JSON: {valid_count}/5")
    print(f"Correct routing: {correct_count}/5")
    print(f"Accuracy: {correct_count / 5 * 100:.1f}%")

    return valid_count, correct_count

if __name__ == "__main__":
    zero = evaluate_method("zero")
    few = evaluate_method("few")

    print("\n===== FINAL COMPARISON =====")
    print(f"Zero-shot accuracy: {zero[1]}/5")
    print(f"Few-shot accuracy: {few[1]}/5")
    print(f"Zero-shot valid JSON: {zero[0]}/5")
    print(f"Few-shot valid JSON: {few[0]}/5")
    print("\nResults saved inside the results folder.")
