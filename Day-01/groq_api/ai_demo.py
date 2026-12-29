import os
import requests

API_URL = "https://api.groq.com/openai/v1/chat/completions"
MODEL = "openai/gpt-oss-120b"

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise SystemExit("GROQ_API_KEY not found. Set your API key first.")

payload = {
    "model": MODEL,
    "messages": [
        {
            "role": "system",
            "content": "You are a friendly AI learning assistant."
        },
        {
            "role": "user",
            "content": "Explain how Python functions work with a simple example."
        }
    ],
    "temperature": 0.5
}

headers = {
    "Authorization": f"Bearer {api_key}",
    "Content-Type": "application/json"
}

try:
    response = requests.post(
        API_URL,
        headers=headers,
        json=payload,
        timeout=60
    )
    response.raise_for_status()

    result = response.json()
    print("AI Response:\n")
    print(result["choices"][0]["message"]["content"])

except requests.exceptions.RequestException as error:
    print("API request failed:", error)
