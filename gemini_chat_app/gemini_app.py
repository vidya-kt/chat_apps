import google.generativeai as genai
import os

# Set API key
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model = genai.GenerativeModel("gemini-2.5-flash")

print("Gemini Chat App (type 'exit' to quit)\n")

while True:
    user_input = input("You: ")

    if user_input.lower() == "exit":
        break

    response = model.generate_content(user_input)

    print("Bot:", response.text)