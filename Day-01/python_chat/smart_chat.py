import os
import requests

API_URL = "https://api.groq.com/openai/v1/chat/completions"
MODEL = "openai/gpt-oss-120b"

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise SystemExit("GROQ_API_KEY not found. Set your API key first.")

messages = [
    {
        "role": "system",
        "content": "You are a Python tutor. Explain concepts simply with examples."
    }
]

print("Python Learning Chat (type 'exit' to stop)")

while True:
    question = input("\nYou: ").strip()

    if question.lower() == "exit":
        print("Chat ended.")
        break

    if not question:
        continue

    messages.append({"role": "user", "content": question})

    try:
        response = requests.post(
            API_URL,
            headers={"Authorization": f"Bearer {api_key}"},
            json={"model": MODEL, "messages": messages},
            timeout=60
        )
        response.raise_for_status()

        answer = response.json()["choices"][0]["message"]["content"]
        print("\nAI:", answer)
        messages.append({"role": "assistant", "content": answer})

    except requests.exceptions.RequestException as error:
        print("Request failed:", error)
        messages.pop()
