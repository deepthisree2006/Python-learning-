
import os
import requests
import json

tickets = [
    "I cannot log in to my account. It says incorrect password.",
    "I was charged twice for my monthly subscription.",
    "The application crashes whenever I upload a file.",
    "My order has not arrived even though the delivery date has passed.",
    "I want to cancel my subscription and request a refund."
]

categories = [
    "Account",
    "Billing",
    "Technical",
    "Shipping",
    "Cancellation"
]

prompt = """
Classify the following support ticket into exactly one category:
Account, Billing, Technical, Shipping, Cancellation.

Return only the category name.

Ticket: {ticket}
"""

def groq_classify(ticket):
    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        return "GROQ_API_KEY not found"

    response = requests.post(
        "https://api.groq.com/openai/v1/chat/completions",
        headers={
            "Authorization": f"Bearer {api_key}",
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


def ollama_classify(ticket):
    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "llama3.2",
            "prompt": prompt.format(ticket=ticket),
            "stream": False,
            "options": {"temperature": 0}
        },
        timeout=120
    )

    response.raise_for_status()
    return response.json()["response"].strip()


def main():
    groq_score = 0
    ollama_score = 0

    for i, ticket in enumerate(tickets):
        print(f"\nTicket {i + 1}: {ticket}")

        try:
            groq_result = groq_classify(ticket)
            print("Groq:", groq_result)

            if groq_result.lower().strip(" .") == categories[i].lower():
                groq_score += 1

        except Exception as e:
            print("Groq Error:", e)

        try:
            ollama_result = ollama_classify(ticket)
            print("Ollama:", ollama_result)

            if ollama_result.lower().strip(" .") == categories[i].lower():
                ollama_score += 1

        except Exception as e:
            print("Ollama Error:", e)

    print("\n--- ZERO-SHOT RESULTS ---")
    print(f"Groq Routing Score: {groq_score}/5")
    print(f"Ollama Routing Score: {ollama_score}/5")


if __name__ == "__main__":
    main()
