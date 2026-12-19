import csv
import ollama

# ---------- TOOL 1: Open-status customers ----------
def tool_open_customers():
    names = []
    with open('customers.csv', 'r') as f:
        reader = csv.DictReader(f)
        for row in reader:
            if row['status'] == 'Open':
                names.append(row['customer'])
    return f"{len(names)} customers are Open: {', '.join(names)}"

# ---------- TOOL 2: High-value customers (amount > 50,000) ----------
def tool_high_value_customers():
    pairs = []
    with open('customers.csv', 'r') as f:
        reader = csv.DictReader(f)
        for row in reader:
            amount = int(row['amount'])
            if amount > 50000:
                pairs.append((row['customer'], amount))
    details = ", ".join(f"{name}: {amount}" for name, amount in pairs)
    return f"{len(pairs)} customers have amount above 50,000: {details}"

# ---------- TOOL 3: Total amount ----------
def tool_total_amount():
    total = 0
    with open('customers.csv', 'r') as f:
        reader = csv.DictReader(f)
        for row in reader:
            total += int(row['amount'])
    return f"Total amount across all customers is {total}"

# ---------- Agent's "brain": model decides WHICH tool, with examples to guide it ----------
def pick_tool(user_question):
    prompt = f"""You are a router for a customer-data agent with exactly 3 tools. Reply with EXACTLY ONE WORD: open, highvalue, total, or none.

Here are examples of how to route questions:

Q: "kaunse customers open hain" -> open
Q: "kitne customer open hai" -> open
Q: "how many customers are active" -> open

Q: "kis customer ka amount 50000 se zyada hai" -> highvalue
Q: "which customers ordered a lot" -> highvalue

Q: "total amount kitna hai" -> total
Q: "kul kitna paisa hai sabka milakar" -> total
Q: "sum of all orders" -> total

Q: "aaj mausam kaisa hai" -> none
Q: "tell me a joke" -> none

Rules:
- "kitne" / "how many" / "count" about customers -> usually means "open" (counting Open customers), NOT total amount.
- "kitna" / "total" / "kul" about amount/paisa/rupees -> means "total".
- If truly unsure or unrelated to customer data, answer "none". Never guess just to give an answer.

Now route this question:
Q: "{user_question}"

Answer with one word only: open, highvalue, total, or none."""

    response = ollama.chat(model='qwen2.5:1.5b', messages=[
        {'role': 'user', 'content': prompt}
    ])
    choice = response['message']['content'].strip().lower()
    return choice

# ---------- Main agent loop ----------
def run_agent(user_question):
    choice = pick_tool(user_question)
    print(f"[Agent ne chuna tool: {choice}]")

    if "open" in choice:
        result = tool_open_customers()
    elif "highvalue" in choice or "high" in choice:
        result = tool_high_value_customers()
    elif "total" in choice:
        result = tool_total_amount()
    elif "none" in choice:
        result = "Yeh sawaal customer-data agent ke tools se match nahi karta. Main sirf Open customers, high-value customers, ya total amount jaise sawaal ka jawab de sakta hoon."
    else:
        result = f"Agent samajh nahi paya kaunsa tool chalana hai (model ne kaha: '{choice}'). Koi tool nahi chalaya."

    print(f"\nResult:\n{result}")

# ---------- Test it ----------
if __name__ == "__main__":
    question = input("Apna sawaal poochho (jaise: 'kaunse customers open hain?' ya 'total amount kitna hai?'): ")
    run_agent(question)