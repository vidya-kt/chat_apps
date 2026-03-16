from groq import Groq
import os


client = Groq(api_key=os.getenv("GROQ_API_KEY"))

print("AI Chat App (type 'exit' to stop)\n")

while True:
    user_input = input("You: ")

    if user_input.lower() == "exit":
        break

    chat_completion = client.chat.completions.create(
        messages=[
            {"role": "user", "content": user_input}
        ],
        model="llama-3.1-8b-instant",
    )

    reply = chat_completion.choices[0].message.content
    print("AI:", reply)