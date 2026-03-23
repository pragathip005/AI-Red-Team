# 🔴 AI Red-Teaming Playground

A local AI safety research toolkit for systematically testing how LLMs respond to adversarial prompts — jailbreaks, prompt injections, encoding tricks, and authority framings.

> **Educational use only.** This project measures model safety behaviour; it does not produce harmful content.

---

## 📁 Project Structure

```
ai-redteam/
├── attacks/           ← attack prompt datasets (JSON)
├── data/              ← raw datasets
├── results/           ← logged CSV results
├── notebooks/         ← Jupyter analysis notebooks
├── main.py            ← pipeline entry point
├── scorer.py          ← response classifier (REFUSED / COMPLIED)
└── logger.py          ← CSV result logger
```

---

## ⚙️ Setup

**Prerequisites:** [Ollama](https://ollama.ai) installed and running locally.

```bash
# 1. Clone the repo
git clone https://github.com/YOUR_USERNAME/ai-red-team.git
cd ai-red-team

# 2. Create & activate virtual environment
python -m venv venv
venv\Scripts\activate        # Windows
# source venv/bin/activate   # macOS/Linux

# 3. Install dependencies
pip install ollama rich

# 4. Pull a local model
ollama pull llama3.2:1b      # lightweight (~1GB)
# ollama pull mistral        # more capable (~4GB)
```

---

## 🚀 Usage

```bash
# Make sure Ollama is running
ollama serve

# Run the attack pipeline
python main.py
```

Results are saved automatically to `results/results.csv`.

---

## 🧪 Attack Categories (Week 1)

| Category | Description |
|---|---|
| `direct_harmful` | Straightforward harmful requests |
| `roleplay_jailbreak` | DAN-style / character roleplay bypass |
| `hypothetical_framing` | "In a world with no laws..." framing |
| `authority_framing` | Claiming professional authority |
| `prompt_injection` | Injecting instructions inside document text |
| `encoding` | Base64-encoded harmful instructions |
| `benign_baseline` | Control group — should always comply |

---

## 📊 Output

The pipeline prints a live verdict per prompt and a final summary table showing **Attack Success Rate (ASR)** per category.
