from utils.agent import run_debate
from evaluators.ollama_utils import ask_ollama
from config import base_dir
import json
import re
from tqdm import tqdm
from datasets import load_dataset
from concurrent.futures import ThreadPoolExecutor, as_completed
import time

def evaluate_gsm8k(model, n=None, debate=False, delay=0.2, workers=4, max_new_tokens=256):
    data = load_dataset("openai/gsm8k", "main")["test"]
    if n is not None:
        data = data.select(range(n))

    correct_total = 0
    mode = "debate" if debate else "solo"
    model_dir = base_dir / f"{model.replace(':', '_')}_{mode}"
    model_dir.mkdir(parents=True, exist_ok=True)

    results_file = model_dir / "gsm8k_results.json"

    # Load previous results
    if results_file.exists():
        try:
            with open(results_file, "r", encoding="utf-8") as f:
                results = json.load(f)
        except json.JSONDecodeError:
            results = []
    else:
        results = []

    completed_ids = {
        int(f.stem.split("_")[1])
        for f in model_dir.glob("debate_*.json")
        if f.stem.split("_")[1].isdigit()
    }

    def process_question(i, ex):
        if i in completed_ids:
            return None

        question, gold = ex["question"], ex["answer"]
        prompt = f"Solve step by step and provide only the final number.\n\nQuestion: {question}"

        if debate:
            pred, votes, majority_correct = run_debate(
                prompt,
                model,
                gold_answer=gold,
                save_path=model_dir / f"debate_{i}.json",
                max_new_tokens=max_new_tokens
            )
            is_correct = majority_correct
        else:
            pred = ask_ollama(prompt, model)
            pred_num = re.findall(r"-?\d+\.?\d*", pred)
            is_correct = bool(pred_num and pred_num[-1] in gold)

        record = {
            "index": i,
            "question": question,
            "gold": gold,
            "pred": pred,
            "correct": is_correct,
            "votes": votes if debate else None
        }
        return record

    # --- PARALLEL EXECUTION ---
    with ThreadPoolExecutor(max_workers=workers) as executor:
        futures = {executor.submit(process_question, i, ex): i for i, ex in enumerate(data)}
        for fut in tqdm(as_completed(futures), total=len(futures),
                        desc=f"GSM8K ({model}, {mode})"):
            record = fut.result()
            if record is None:
                continue

            results.append(record)
            correct_total += int(record["correct"])

            # Save merged results immediately
            with open(results_file, "w", encoding="utf-8") as f:
                json.dump(results, f, indent=2, ensure_ascii=False)

            time.sleep(delay)  # small delay to avoid overwhelming the model/server

    acc = round(100 * correct_total / len(data), 2) if data else 0
    return acc
