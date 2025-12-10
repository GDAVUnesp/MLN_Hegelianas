import json
import time
import re
from pathlib import Path
from tqdm import tqdm
from datasets import load_dataset
from concurrent.futures import ThreadPoolExecutor, as_completed

from config import base_dir
from evaluators.ollama_utils import ask_ollama, preload_model, restart_ollama_service
from utils.agent import run_debate

def parse_letter_from_response(pred: str) -> str | None:
    if not pred:
        return None
    match = re.search(r"\b([ABCD])\b", pred.upper())
    return match.group(1) if match else None

def mmlu_check(pred, gold):
    letter_to_index = {"A": 0, "B": 1, "C": 2, "D": 3}
    pred = pred.upper()
    if pred in letter_to_index:
        return letter_to_index[pred] == int(gold)
    return False

def evaluate_mmlu(model, n=None, debate=False, delay=0.2, max_new_tokens=256, workers=4):
    allowed_domains = ["philosophy", "economics", "physics"]
    dataset = load_dataset("cais/mmlu", "all")["test"]
    filtered_data = [ex for ex in dataset if any(dom in ex["subject"].lower() for dom in allowed_domains)]
    if n is not None:
        filtered_data = filtered_data[:n]

    model_dir = base_dir / model.replace(":", "_") / ("debate" if debate else "solo")
    model_dir.mkdir(parents=True, exist_ok=True)

    completed_ids = {
        int(f.stem.split("_")[1])
        for f in model_dir.glob("debate_*.json")
        if f.stem.split("_")[1].isdigit()
    }
    print(f"Resuming from previous run — {len(completed_ids)} items already completed.")

    results_by_domain = {}
    correct_total = 0

    restart_ollama_service()
    time.sleep(1)
    preload_model(model)
    time.sleep(1)

    # --- TASK FUNCTION ---
    def process_question(i, ex):
        if i in completed_ids:
            return None

        domain = ex["subject"].lower()
        for dom in allowed_domains:
            if dom in domain:
                domain = dom
                break

        question, choices, gold = ex["question"], ex["choices"], ex["answer"]
        options_text = "\n".join([f"{chr(65+j)}) {c}" for j, c in enumerate(choices)])
        prompt = f"{question}\n{options_text}\nAnswer only with the correct letter (A, B, C, or D)."

        save_path = model_dir / f"debate_{i}.json"

        if debate:
            pred, votes, majority_correct = run_debate(
                prompt,
                model,
                gold_answer=gold,
                save_path=save_path,
                max_new_tokens=max_new_tokens
            )
            is_correct = majority_correct
        else:
            pred = ask_ollama(prompt, model=model, max_retries=2, timeout=60)
            pred_letter = parse_letter_from_response(pred)
            is_correct = mmlu_check(pred_letter, gold) if pred_letter else False

            with open(save_path, "w", encoding="utf-8") as f:
                json.dump({
                    "index": i,
                    "question": question,
                    "choices": choices,
                    "gold": gold,
                    "pred": pred,
                    "correct": is_correct
                }, f, ensure_ascii=False, indent=2)

        return domain, {
            "index": i,
            "question": question,
            "choices": choices,
            "gold": gold,
            "pred": pred,
            "correct": is_correct,
            "votes": votes if debate else None
        }

    # --- PARALLEL EXECUTION WITH LIVE MERGE ---
    with ThreadPoolExecutor(max_workers=workers) as executor:
        futures = {executor.submit(process_question, i, ex): i for i, ex in enumerate(filtered_data)}
        for fut in tqdm(as_completed(futures), total=len(futures), desc=f"MMLU ({model}, {'debate' if debate else 'solo'})"):
            res = fut.result()
            if res is None:
                continue

            domain, record = res
            correct_total += int(record["correct"])
            results_by_domain.setdefault(domain, [])

            # Domain directory
            domain_dir = model_dir / domain
            domain_dir.mkdir(parents=True, exist_ok=True)
            results_file = domain_dir / "results.json"

            # Load previous results if they exist
            if results_file.exists():
                try:
                    with open(results_file, "r", encoding="utf-8") as f:
                        old_results = json.load(f)
                except json.JSONDecodeError:
                    old_results = []
            else:
                old_results = []

            # Avoid duplicate indices
            existing_indices = {r["index"] for r in old_results}
            if record["index"] not in existing_indices:
                old_results.append(record)

            # Save merged results
            with open(results_file, "w", encoding="utf-8") as f:
                json.dump(old_results, f, indent=2, ensure_ascii=False)

            # Keep in memory
            results_by_domain[domain] = old_results

            time.sleep(delay)

    acc = round(100 * correct_total / len(filtered_data), 2) if filtered_data else 0
    return acc
