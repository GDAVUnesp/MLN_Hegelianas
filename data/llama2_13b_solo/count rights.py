import os
import json
import csv

# JSON file name (place it in the same folder as this script)
json_filename = "gsm8k_results.json"
directory = os.path.dirname(os.path.abspath(__file__))
filepath = os.path.join(directory, json_filename)

# Counters
correct_true = 0
correct_false = 0

# Read the JSON file
with open(filepath, "r", encoding="utf-8") as f:
    data = json.load(f)  # data is a list of questions

# Count corrects
for item in data:
    if item.get("correct") is True:
        correct_true += 1
    else:
        correct_false += 1

total_questions = correct_true + correct_false
percent_correct = (correct_true / total_questions * 100) if total_questions > 0 else 0

# Save summary to CSV
csv_filename = os.path.join(directory, "correct_summary.csv")
with open(csv_filename, "w", newline="", encoding="utf-8") as csvfile:
    writer = csv.writer(csvfile)
    writer.writerow(["Total Questions", "Correct True", "Correct False", "Percent Correct"])
    writer.writerow([total_questions, correct_true, correct_false, f"{percent_correct:.2f}%"])

print(f"Processed {total_questions} questions.")
print(f"Correct True: {correct_true}, Correct False: {correct_false}, Percent Correct: {percent_correct:.2f}%")
print(f"Summary saved to '{csv_filename}'")
