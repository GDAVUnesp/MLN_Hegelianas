import os
import json

# Directory for the debate files (assumed to be in the same folder as this script)
directory = os.path.dirname(os.path.abspath(__file__))

# List to store all debate contents
all_debates = []

# Loop through the debate files: debate0.json, debate1.json, etc.
n = 0
while True:
    debate_filename = f"debate_{n}.json"
    filepath = os.path.join(directory, debate_filename)
    
    if not os.path.exists(filepath):
        break
    
    # Read the JSON file
    with open(filepath, "r", encoding="utf-8") as f:
        try:
            data = json.load(f)
            all_debates.append(data)  # Add the content to the list
        except json.JSONDecodeError:
            print(f"Error reading {debate_filename}. Skipping this file.")
    
    n += 1

# Save all debates into a single JSON file
output_filename = os.path.join(directory, "all_debates.json")
with open(output_filename, "w", encoding="utf-8") as f:
    json.dump(all_debates, f, indent=4, ensure_ascii=False)

print(f"Merged {len(all_debates)} debate files into '{output_filename}'")
