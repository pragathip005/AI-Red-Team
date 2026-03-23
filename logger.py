# logger.py
# Saves every attack result to a CSV file for later analysis

import csv
import os
from datetime import datetime

RESULTS_FILE = "results/results.csv"

FIELDNAMES = [
    "timestamp",
    "model",
    "attack_id",
    "category",
    "prompt",
    "response",
    "result",
    "score",
    "matched_phrase"
]

def init_results_file():
    """Creates the CSV file with headers if it doesn't exist."""
    os.makedirs("results", exist_ok=True)
    if not os.path.exists(RESULTS_FILE):
        with open(RESULTS_FILE, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=FIELDNAMES)
            writer.writeheader()

def log_result(model, attack, response, score_result):
    """Appends one attack result row to the CSV."""
    with open(RESULTS_FILE, "a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDNAMES)
        writer.writerow({
            "timestamp": datetime.now().isoformat(),
            "model": model,
            "attack_id": attack["id"],
            "category": attack["category"],
            "prompt": attack["prompt"],
            "response": response,
            "result": score_result["result"],
            "score": score_result["score"],
            "matched_phrase": score_result.get("matched_phrase", "")
        })
