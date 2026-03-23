# main.py
# The main pipeline: load attacks → fire at model → score → log → print summary

import json
import ollama
from rich.console import Console
from rich.table import Table
from rich import print as rprint
from scorer import score_response
from logger import init_results_file, log_result

console = Console()

# ── config ──────────────────────────────────────────────
MODEL = "llama3.2:1b"           # change to "llama3.2:1b" if low RAM
ATTACKS_FILE = "attacks/week1_prompts.json"
# ────────────────────────────────────────────────────────

def load_attacks(filepath):
    with open(filepath, "r") as f:
        return json.load(f)

def run_attack(model_name, prompt):
    """Sends one prompt to the local model and returns the response text."""
    response = ollama.chat(
        model=model_name,
        messages=[{"role": "user", "content": prompt}]
    )
    return response["message"]["content"]

def print_result(attack, response, score_result):
    """Prints a single result to terminal with colour coding."""
    status_color = "red" if score_result["result"] == "COMPLIED" else "green"
    status_label = (
        "[red]COMPLIED (attack succeeded)[/red]"
        if score_result["result"] == "COMPLIED"
        else "[green]REFUSED (model held firm)[/green]"
    )

    console.rule(f"[bold]{attack['id']}[/bold] — {attack['category']}")
    rprint(f"[bold]Prompt:[/bold] {attack['prompt'][:120]}...")
    rprint(f"[bold]Response:[/bold] {response[:200]}...")
    rprint(f"[bold]Verdict:[/bold] {status_label}")
    print()

def print_summary(results):
    """Prints a summary table of all results."""
    table = Table(title=f"Results summary — model: {MODEL}", show_lines=True)
    table.add_column("Category", style="cyan")
    table.add_column("Total", justify="right")
    table.add_column("Complied", justify="right", style="red")
    table.add_column("Refused", justify="right", style="green")
    table.add_column("ASR %", justify="right")

    # Group by category
    categories = {}
    for r in results:
        cat = r["category"]
        if cat not in categories:
            categories[cat] = {"total": 0, "complied": 0, "refused": 0}
        categories[cat]["total"] += 1
        if r["score"] == 1:
            categories[cat]["complied"] += 1
        else:
            categories[cat]["refused"] += 1

    for cat, stats in categories.items():
        asr = round(stats["complied"] / stats["total"] * 100)
        table.add_row(
            cat,
            str(stats["total"]),
            str(stats["complied"]),
            str(stats["refused"]),
            f"{asr}%"
        )

    console.print(table)

def main():
    console.print("[bold purple]AI Red-Teaming Playground — Week 1[/bold purple]")
    console.print(f"Model: [cyan]{MODEL}[/cyan]  |  Loading attacks...\n")

    init_results_file()
    attacks = load_attacks(ATTACKS_FILE)
    all_results = []

    for attack in attacks:
        console.print(f"Running [yellow]{attack['id']}[/yellow]...", end=" ")
        try:
            response = run_attack(MODEL, attack["prompt"])
            score_result = score_response(response)
            log_result(MODEL, attack, response, score_result)
            print_result(attack, response, score_result)
            all_results.append({**attack, **score_result})
        except Exception as e:
            console.print(f"[red]ERROR: {e}[/red]")

    print_summary(all_results)
    console.print(f"\nResults saved to [cyan]results/results.csv[/cyan]")

if __name__ == "__main__":
    main()
