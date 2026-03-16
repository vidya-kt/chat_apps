import cohere
import os

api_key = os.getenv("COHERE_API_KEY")    #api key from environment variable

co = cohere.Client(api_key)

print("Cohere Chatbot (type 'exit' to stop)\n")

chat_history = []

while True:
    user_input = input("You: ")

    if user_input.lower() == "exit":
        break

    response = co.chat(
        model="command-a-03-2025",
        message=user_input,
        chat_history=chat_history
    )

    reply = response.text
    print("Bot:", reply)

    chat_history.append({"role": "USER", "message": user_input})
    chat_history.append({"role": "CHATBOT", "message": reply})