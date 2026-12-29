import os
import requests

API_URL = "https://api.groq.com/openai/v1/chat/completions"
MODEL = "openai/gpt-oss-120b"

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise SystemExit("GROQ_API_KEY not found. Set your API key first.")

conversation = [
    {
        "role": "system",
        "content": "You are a beginner-friendly Python tutor. Give short explanations and simple examples."
    }
]

questions = [
    "What is a Python list?",
    "How can I add a new item to that list?"
]

for question in questions:
    print("\nYou:", question)
    conversation.append({"role": "user", "content": question})

    try:
        response = requests.post(
            API_URL,
            headers={
                "Authorization": f"Bearer {api_key}",
                "Content-Type": "application/json"
            },
            json={
                "model": MODEL,
                "messages": conversation
            },
            timeout=60
        )
        response.raise_for_status()

        answer = response.json()["choices"][0]["message"]["content"]
        print("AI:", answer)
        conversation.append({"role": "assistant", "content": answer})

    except requests.exceptions.RequestException as error:
        print("API error:", error)
        break
