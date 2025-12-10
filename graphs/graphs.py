import matplotlib.pyplot as plt
import numpy as np
import json
from pathlib import Path
from config import base_dir  # Ensure this import works correctly based on your project structure

def load_results(file_path):
    """ Helper function to load JSON results """
    if not file_path.exists():
        return []
    with open(file_path, 'r', encoding='utf-8') as f:
        try:
            return json.load(f)
        except json.JSONDecodeError:
            return []

def calculate_accuracy(results):
    """ Calculate accuracy based on the final_verdict field (for debate results) """
    correct = 0
    incorrect = 0

    for result in results:
        final_verdict = result.get('final_verdict', '').lower()
        if final_verdict == "correct":
            correct += 1
        elif final_verdict == "incorrect":
            incorrect += 1
    
    total = correct + incorrect
    return (correct / total) * 100 if total > 0 else 0

def calculate_solo_accuracy(results):
    """ Calculate accuracy for solo results based on the 'correct' field """
    correct = sum(1 for result in results if result.get('correct', False) is True)
    total = len(results)
    return (correct / total) * 100 if total > 0 else 0

# Function 1: GSM8K Solo Accuracy for Every Model
def plot_gsm8k_solo_accuracy(results_dir, models):
    """ Generate bar graph for GSM8K Solo Accuracy """
    dataset = 'GSM8K'
    solo_accuracy = {}

    # Load Solo Results for each model
    for model in models:
        solo_file = Path(results_dir) / f'{model}_solo/gsm8k_results.json'  # Ensure correct path structure
        solo_data = load_results(solo_file)
        solo_accuracy[model] = calculate_solo_accuracy(solo_data)

    # Plot Bar Graph for GSM8K Solo Accuracy
    fig, ax = plt.subplots(figsize=(10, 6))
    x = np.arange(len(models))

    ax.bar(x, [solo_accuracy[model] for model in models], color='b', label="Solo Accuracy")

    ax.set_xlabel("Model")
    ax.set_ylabel("Accuracy (%)")
    ax.set_title(f"{dataset} Solo Accuracy for Each Model")
    ax.set_xticks(x)
    ax.set_xticklabels(models)
    ax.legend()
    ax.grid(axis='y')
    plt.tight_layout()
    plt.savefig(base_dir / 'gsm8k_solo_accuracy.png')
    plt.close()

# Function 2: GSM8K Debate Accuracy for Each Model
def plot_gsm8k_debate_accuracy(results_dir, models):
    """ Generate bar graph for GSM8K Debate Accuracy """
    dataset = 'GSM8K'
    debate_accuracy = {}

    # Load Debate Results for each model
    for model in models:
        debate_accuracy[model] = []
        n = 0
        while True:
            debate_file = Path(results_dir) / f'{model}_debate/debate_{n}.json'
            if not debate_file.exists():
                break
            debate_data = load_results(debate_file)
            debate_accuracy[model].append(calculate_accuracy(debate_data))
            n += 1

    # Plot Bar Graph for GSM8K Debate Accuracy
    fig, ax = plt.subplots(figsize=(10, 6))
    x = np.arange(len(models))

    # Debate Bars
    for i, dataset in enumerate([dataset]):
        ax.bar(x + (i + 1) * 0.35, [np.mean(debate_accuracy[model]) for model in models], width=0.35, label=f"Debate {dataset}")

    ax.set_xlabel("Model")
    ax.set_ylabel("Accuracy (%)")
    ax.set_title(f"{dataset} Debate Accuracy for Each Model")
    ax.set_xticks(x)
    ax.set_xticklabels(models)
    ax.legend()
    ax.grid(axis='y')
    plt.tight_layout()
    plt.savefig(base_dir / 'gsm8k_debate_accuracy.png')
    plt.close()

# Function 3: MMLU Line Graph for Debate Performance Across Domains
def plot_mmlu_debate_line_graph(results_dir, models):
    """ Generate line graph for MMLU Debate (Economics, Philosophy, Physics) """
    domains = ['economics', 'philosophy', 'physics']
    debate_accuracy = {model: [] for model in models}

    # Load Debate Results for each model and domain
    for model in models:
        for domain in domains:
            debate_file = Path(results_dir) / f'{model}_debate/{domain}/results.json'
            debate_data = load_results(debate_file)
            debate_accuracy[model].append(calculate_accuracy(debate_data))

    # Plot Line Graph for MMLU Debate Performance
    fig, ax = plt.subplots(figsize=(10, 6))
    for model in models:
        ax.plot(domains, debate_accuracy[model], label=f"{model} - Debate", marker='o', linestyle='--')

    ax.set_xlabel("Domain")
    ax.set_ylabel("Accuracy (%)")
    ax.set_title("MMLU Debate Performance Across Domains")
    ax.legend()
    ax.grid(True)
    plt.tight_layout()
    plt.savefig(base_dir / 'mmlu_debate_performance.png')
    plt.close()

# Function 4: MMLU Line Graph with All Domains by Model (Solo)
def plot_mmlu_solo_line_graph(results_dir, models):
    """ Generate line graph for MMLU Solo (Economics, Philosophy, Physics) """
    domains = ['economics', 'philosophy', 'physics']
    solo_accuracy = {model: [] for model in models}

    # Load Solo Results for each model and domain
    for model in models:
        for domain in domains:
            solo_file = Path(results_dir) / f'{model}_solo/{domain}/results.json'
            solo_data = load_results(solo_file)
            solo_accuracy[model].append(calculate_solo_accuracy(solo_data))

    # Plot Line Graph for MMLU Solo Performance
    fig, ax = plt.subplots(figsize=(10, 6))
    for model in models:
        ax.plot(domains, solo_accuracy[model], label=f"{model} - Solo", marker='o', linestyle='-')

    ax.set_xlabel("Domain")
    ax.set_ylabel("Accuracy (%)")
    ax.set_title("MMLU Solo Performance Across Domains")
    ax.legend()
    ax.grid(True)
    plt.tight_layout()
    plt.savefig(base_dir / 'mmlu_solo_performance.png')
    plt.close()

# Combined function to generate all the graphs
def generate_graphs(base_dir, models):
    """ Generate all the graphs for given models and base directory """
    print(f"Generating graphs for models: {models}...")

    # Ensure the base_dir exists
    if not base_dir.exists():
        print(f"Error: The base directory '{base_dir}' does not exist!")
        return

    # Call all individual graph plotting functions
    plot_gsm8k_solo_accuracy(base_dir, models)
    plot_gsm8k_debate_accuracy(base_dir, models)
    plot_mmlu_debate_line_graph(base_dir, models)
    plot_mmlu_solo_line_graph(base_dir, models)

    print(f"All graphs have been saved in {base_dir}")

