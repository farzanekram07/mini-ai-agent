# Mini AI Agent — Customer Data Router

A small, local AI agent built for learning purposes using Ollama + Qwen2.5 (1.5B, runs fully offline/local, no internet/API calls).

## What it does

Given a plain-language question about customer data (e.g. "which customers are open?", "total amount kitna hai?"),
the agent:
1. Uses a local LLM (Qwen2.5:1.5b via Ollama) only to **decide which tool to run** — it never does the actual counting/math itself.
2. Runs a deterministic Python function (the real "tool") to read `customers.csv` and compute the exact answer.
3. If the question doesn't match any tool, the model is explicitly instructed to say "none" rather than guess — this was added after testing showed small models will otherwise force a wrong answer onto unrelated questions.

## Why built this way (lessons learned)

- **Never let a small LLM do counting, filtering or math** — it hallucinates or misses items. Python does all of that; the model only phrases results or picks a tool.
- **A router needs an explicit "I don't know" option** — without one, a small model will always force-pick one of the given choices, even for unrelated questions.
- **Few-shot examples in the prompt fix small-model routing accuracy far more than strict rules alone** — adding 2-3 sample Q→tool pairs per tool noticeably reduced misrouting on typos and ambiguous phrasing.
- Always keep a verification step that prints the deterministic numbers separately from the model's natural-language sentence — never trust the model's own stated numbers.

## Setup

```bash
python3 -m venv venv
source venv/bin/activate
pip install ollama

# install Ollama (if not already): https://ollama.com
ollama pull qwen2.5:1.5b
```

## Run

```bash
python3 agent.py
```
Then type a question, e.g. `kaunse customers open hain?` or `total amount kitna hai?`

## Data

`customers.csv` is 100% fake/sample data generated for this exercise — no real company data, names or identifiers are used anywhere in this repo.

## Status

Learning project — not production code. Next planned steps: making the agent read-only/sandboxed, adding output validation, and testing with a larger model on GPU (Kaggle/Colab) for comparison.