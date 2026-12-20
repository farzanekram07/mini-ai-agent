# Mini AI Agent — Customer Data Assistant

A small, local AI agent that answers questions about a customer dataset (`customers.csv`) using a local LLM (Ollama + Qwen) to decide which tool to call — not to do the counting or math itself.

All data in this project is 100% fake/sample data, used only for learning. No real company data is used anywhere in this repository.

## How it works

The agent has exactly 3 deterministic tools, each backed by plain Python (not the model):
- **open** — lists/counts customers with status "Open"
- **highvalue** — finds customers above a given amount
- **total** — sums the total amount across all customers

A small local LLM acts only as a **router**: given a question, it picks one of `open`, `highvalue`, `total`, or `none` (when the question is unrelated or unclear). The model never counts, filters, or does math itself — it only decides which tool to call.

## Key lessons learned

- **Never trust a small model to count or calculate.** Python tools do the real work; the model only routes.
- **Few-shot examples matter a lot.** Giving 2–3 worked examples per category in the prompt made routing far more accurate than rules alone — especially on typos and mixed Hindi-English phrasing.
- **Always keep a "none" escape hatch.** When a question doesn't clearly match a tool, the model should say so rather than guess — this is safer than forcing an answer.
- **Read-only safety matters.** The agent must never be able to modify or delete the source data.

## Safety

`customers.csv` is locked read-only at the OS level (`chmod 444`), and `agent.py` runs a code-level check (`verify_read_only()`) before starting, confirming the file cannot be modified or deleted by the agent. To edit the data yourself, temporarily restore write access with `chmod 644 customers.csv`, then set it back to `chmod 444` afterward.

## Running it

```bash
python3 -m venv venv
source venv/bin/activate
pip install ollama
ollama pull qwen2.5:1.5b   # or whichever model you're using
python3 agent.py
```

## Kaggle GPU Test (kaggle-gpu-test/)

A notebook testing a larger local LLM (Qwen2.5 7B) on Kaggle's free GPU (2x T4), using only fake data — separate from the main agent above.

What it does:
1. Runs Ollama with Qwen2.5 7B on GPU.
2. Compares tool routing against the small 1.5B model used in the main agent.
3. Generates 3 fake business-document PDFs (quotation, invoice, delivery note).
4. Extracts text from the PDFs, then degrades them (rotate + blur, like a scanned copy) and reads them back with OCR.
5. Asks the model to classify each document's type.

Lessons:
- The 7B model routes questions more reliably than the 1.5B one, but not perfectly.
- OCR on degraded scans breaks fine details (dates, amounts, addresses), but document titles often survive.
- Document type was correctly identified in all 3 cases — even on degraded OCR text — but 3 files is a small sample, a hint not proof.
- Real-world use still needs a hand-checked sample before trusting any accuracy number.

No real company data is used anywhere in this folder — company names, customers and amounts are all fictional.
