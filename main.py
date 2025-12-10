import pandas as pd
import time
from config import base_dir
from evaluators.gsm8k_eval import evaluate_gsm8k
from evaluators.winogrande_eval import evaluate_winogrande
from evaluators.mmlu_eval import evaluate_mmlu
from evaluators.ollama_utils import preload_model, restart_ollama_service
from graphs.graphs import generate_graphs

def evaluate_all_models(models, n=None, use_debate=False, max_new_tokens=256, workers=4):
    summary = []

    for model in models:
        print(f"\nEvaluating model: {model}")

        # Restart and preload Ollama service once per model
        restart_ollama_service()
        time.sleep(1)
        preload_model(model)
        time.sleep(1)

        # --- MMLU ---
        mmlu_acc = evaluate_mmlu(
            model,
            n=n,
            debate=use_debate,
            delay=0.2,
            max_new_tokens=max_new_tokens,
            workers=workers
        )

        # --- GSM8K ---
        gsm8k_acc = evaluate_gsm8k(
            model,
            n=n,
            debate=use_debate,
            delay=0.2,
            max_new_tokens=max_new_tokens,
            workers=workers
        )
        # wino_acc = evaluate_winogrande(model, n, use_debate)

        summary.extend([
            {"Model": model, "Dataset": "MMLU", "Accuracy (%)": mmlu_acc},
            {"Model": model, "Dataset": "GSM8K", "Accuracy (%)": gsm8k_acc},
            # {"Model": model, "Dataset": "Winogrande", "Accuracy (%)": wino_acc},
        ])

        # Save per-model CSV
        model_dir = base_dir / model.replace(":", "_") / ("debate" if use_debate else "solo")
        model_dir.mkdir(parents=True, exist_ok=True)
        pd.DataFrame([{
            "MMLU (%)": mmlu_acc,
            "GSM8K (%)": gsm8k_acc,
            # "Winogrande (%)": wino_acc
        }]).to_csv(model_dir / "summary.csv", index=False)

    # --- Save overall summary ---
    #df_summary = pd.DataFrame(summary)
    #df_summary.to_csv(base_dir / "overall_summary.csv", index=False)
    #print("\nOverall results:")
    #print(df_summary.pivot(index='Model', columns='Dataset', values='Accuracy (%)').to_markdown())

    generate_graphs(base_dir, models)

if __name__ == "__main__":
    #models = ["gemma3:12b", "mistral-nemo:12b", "llama2:13b", "quen3:14b", "phi4:14b"]
    #models = ["gemma3:12b", "phi3:3.8b", "llama3.1:8b", "mistral:7b", "phi3:14b"]
    models = ["mistral-nemo:12b"]
    #models = ["llama2:13b"]
    #models = ["phi3:14b"]
    #models = ["gemma3:12b", "mistral-nemo:12b", "llama2:13b"]
    evaluate_all_models(models, n=None, use_debate=True, max_new_tokens=256, workers=4) #none to execute the entire dataset (MMLU ONLY PHILOSOPHY, PHYSICS AND ECONOMICS)


    #single model
    #evaluate_all_models(models, n=10, use_debate=False)
    #multi-agent debate
    #evaluate_all_models(models, n=10, use_debate=True)
