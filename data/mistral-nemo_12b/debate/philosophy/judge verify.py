import json
import csv
import os

directory = os.path.dirname(os.path.abspath(__file__))
json_path = os.path.join(directory, "results.json")
csv_path = os.path.join(directory, "judge_match_percentage.csv")

with open(json_path, "r", encoding="utf-8") as f:
    data = json.load(f)

total_votes = 0
matching_votes = 0

for item in data:
    gold_correct = item.get("correct")  # True or False
    gold_label = "Correct" if gold_correct else "Incorrect"

    for v in item.get("votes", []):
        judge_vote = v.get("vote")  # "Correct" or "Incorrect"

        total_votes += 1
        if judge_vote == gold_label:
            matching_votes += 1

percentage = (matching_votes / total_votes * 100) if total_votes > 0 else 0

# Save to CSV
with open(csv_path, "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["total_votes", "matching_votes", "percentage_match"])
    writer.writerow([total_votes, matching_votes, f"{percentage:.2f}%"])

print(f"CSV saved to: {csv_path}")
