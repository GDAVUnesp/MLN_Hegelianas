import os
import json
import csv

# Directory for the debate files (assumed to be in the same folder as this script)
directory = os.path.dirname(os.path.abspath(__file__))

# Counters for the debate results
correct_true = 0
correct_false = 0

# We will loop through the debate files: debate0.json, debate1.json, etc.
n = 0  # Start with the first file (debate0.json)
while True:
    # Construct the path for each debate file
    debate_filename = f"debate_{n}.json"
    filepath = os.path.join(directory, debate_filename)
    
    # Check if the file exists. If it doesn't, break the loop
    if not os.path.exists(filepath):
        break
    
    # Read the JSON file
    with open(filepath, "r", encoding="utf-8") as f:
        try:
            data = json.load(f)
        except json.JSONDecodeError:
            print(f"Error reading {debate_filename}. Skipping this file.")
            n += 1
            continue

    # Extract the final verdict and check for correctness
    final_verdict = data.get("final_verdict", "").lower()
    
    # Log the verdict for debugging purposes
    print(f"File: {debate_filename}, Final Verdict: '{final_verdict}'")
    
    if final_verdict == "correct":
        correct_true += 1
    elif final_verdict == "incorrect":
        correct_false += 1
    else:
        print(f"Unexpected final_verdict value in {debate_filename}: '{final_verdict}'")
    
    # Move to the next file
    n += 1

# Calculate the total number of debates processed and the percentage of correct ones
total_debates = correct_true + correct_false
percent_correct = (correct_true / total_debates * 100) if total_debates > 0 else 0

# Save the summary to a CSV file
csv_filename = os.path.join(directory, "debate_summary.csv")
with open(csv_filename, "w", newline="", encoding="utf-8") as csvfile:
    writer = csv.writer(csvfile)
    writer.writerow(["Total Debates", "Correct True", "Correct False", "Percent Correct"])
    writer.writerow([total_debates, correct_true, correct_false, f"{percent_correct:.2f}%"])

# Print the results
print(f"Processed {total_debates} debates.")
print(f"Correct True: {correct_true}, Correct False: {correct_false}, Percent Correct: {percent_correct:.2f}%")
print(f"Summary saved to '{csv_filename}'")
