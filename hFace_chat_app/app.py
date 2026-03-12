import requests
import os

API_URL = "https://router.huggingface.co/v1/chat/completions"

HF_TOKEN = os.getenv("HF_TOKEN")

headers = {
    "Authorization": f"Bearer {HF_TOKEN}",
    "Content-Type": "application/json"
}

print("Hugging Face Chat App (type exit to quit)\n")

while True:
    user_input = input("You: ")

    if user_input.lower() == "exit":
        break

    data = {
        "model": "meta-llama/Meta-Llama-3-8B-Instruct",
        "messages": [
            {"role": "user", "content": user_input}
        ],
        "max_tokens": 100
    }

    response = requests.post(API_URL, headers=headers, json=data)
    result = response.json()

    print("Bot:", result["choices"][0]["message"]["content"])