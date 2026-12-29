import os
import json
import re
import requests

API_URL = "https://api.groq.com/openai/v1/chat/completions"
MODEL = "openai/gpt-oss-120b"

ZERO_SHOT_PROMPT = """
Classify the customer support ticket.
Categories: Billing, Delivery, Account Access, Product Issue.
Priorities: High, Medium, Low.
Teams: Finance Team, Logistics Team, Account Support, Technical Team.
Return exactly one JSON object with keys category, priority, assigned_team.
Do not include explanations or Markdown.
"""

FEW_SHOT_PROMPT = """
Classify the customer support ticket. Return exactly one JSON object.

Examples:
Ticket: My card was charged twice.
{"category":"Billing","priority":"High","assigned_team":"Finance Team"}

Ticket: My package is delayed.
{"category":"Delivery","priority":"Medium","assigned_team":"Logistics Team"}

Ticket: I cannot log into my account.
{"category":"Account Access","priority":"High","assigned_team":"Account Support"}

Allowed categories: Billing, Delivery, Account Access, Product Issue.
Allowed priorities: High, Medium, Low.
Allowed teams: Finance Team, Logistics Team, Account Support, Technical Team.
No explanation. JSON only.
"""

def classify_ticket(message, method):
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        raise ValueError("GROQ_API_KEY is missing.")

    prompt = ZERO_SHOT_PROMPT if method == "zero" else FEW_SHOT_PROMPT

    response = requests.post(
        API_URL,
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json"
        },
        json={
            "model": MODEL,
            "messages": [
                {"role": "system", "content": prompt},
                {"role": "user", "content": message}
            ],
            "temperature": 0,
            "max_tokens": 200,
            "response_format": {"type": "json_object"}
        },
        timeout=60
    )
    response.raise_for_status()

    content = response.json()["choices"][0]["message"]["content"].strip()

    try:
        result = json.loads(content)
    except json.JSONDecodeError:
        match = re.search(r"\{.*\}", content, re.DOTALL)
        if not match:
            print("Could not find JSON in response:", repr(content))
            return None
        try:
            result = json.loads(match.group())
        except json.JSONDecodeError:
            print("Invalid JSON response:", repr(content))
            return None

    if not isinstance(result, dict):
        return None

    return result
