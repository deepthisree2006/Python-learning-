
import os
import json
import requests

tickets = [
    "I cannot log in to my account. It says incorrect password.",
    "I was charged twice for my monthly subscription.",
    "The application crashes whenever I upload a file.",
    "My order has not arrived even though the delivery date has passed.",
    "I want to cancel my subscription and request a refund."
]


prompt = """
Classify this support ticket.

Choose one category:
Account, Billing, Technical, Shipping, Cancellation.

Return ONLY valid JSON in this exact format:
{{
    "category": "Account",
    "confidence": 0.95
}}

Ticket: {ticket}
"""


def groq_test(ticket):
    response = requests.post(
        "https://api.groq.com/openai/v1/chat/completions",
        headers={
            "Authorization": f"Bearer {os.getenv('GROQ_API_KEY')}",
            "Content-Type": "application/json"
        },
        json={
            "model": "qwen/qwen3.8-27b",
            "messages": [
                {"role": "user", "content": prompt.format(ticket=ticket)}
            ],
            "temperature": 0
        },
        timeout=60
    )

    response.raise_for_status()
    return response.json()["choices"][0]["message"]["content"].strip()


def ollama_test(ticket):
    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "llama3.2",
            "prompt": prompt.format(ticket=ticket),
            "stream": False,
            "format": "json",
            "options": {"temperature": 0}
        },
        timeout=120
    )

    response.raise_for_status()
    return response.json()["response"].strip()



def check_json(result):
    try:
        result = result.strip()

        # Remove Markdown code fences
        if result.startswith("```"):
            result = result.replace("```json", "")
            result = result.replace("```", "").strip()

        # Extract JSON object if extra text exists
        start = result.find("{")
        end = result.rfind("}")

        if start == -1 or end == -1:
            return False

        data = json.loads(result[start:end + 1])

        return (
            isinstance(data, dict)
            and isinstance(data.get("category"), str)
            and isinstance(data.get("confidence"), (int, float))
            and not isinstance(data.get("confidence"), bool)
        )

    except (json.JSONDecodeError, TypeError):
        return False



def main():
    groq_score = 0
    ollama_score = 0

    for i, ticket in enumerate(tickets):
        print(f"\nTicket {i + 1}: {ticket}")

        try:
            result = groq_test(ticket)
            print("Groq:", result)

            if check_json(result):
                groq_score += 1
        except Exception as e:
            print("Groq Error:", e)

        try:
            result = ollama_test(ticket)
            print("Ollama:", result)

            if check_json(result):
                ollama_score += 1
        except Exception as e:
            print("Ollama Error:", e)

    print("\n--- JSON VALIDATION RESULTS ---")
    print(f"Groq Valid JSON: {groq_score}/5")
    print(f"Ollama Valid JSON: {ollama_score}/5")


if __name__ == "__main__":
    main()
