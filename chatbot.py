import os
import google.generativeai as genai
from prompts import SYSTEM_PROMPT,SUMMARY_PROMPT
from memory import add_message, build_context

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
model = genai.GenerativeModel("models/gemini-flash-latest")

print("📘 AI Study Assistant (type 'bye' to exit)")

chat_history = []

while True:
    user_input = input("You: ")

    # Exit
    if user_input.lower() == "bye":
        print("Bot: Goodbye! Keep learning 💪")
        break

    # Empty input
    if not user_input.strip():
        print("Bot: Please type something so I can help.")
        continue

    # Very short input
    if len(user_input.strip()) < 4:
        print("Bot: Could you explain a bit more?")
        continue

    # Revise command (AI summary)
    if user_input.lower() == "revise":
        conversation = ""
        for role, msg in chat_history:
            conversation += f"{role}: {msg}\n"

        response = model.generate_content(SUMMARY_PROMPT + conversation)
        print("📘 Revision Summary:")
        print(response.text)
        continue

    # Save user message
    chat_history = add_message(chat_history, "User", user_input)

    # Build context
    context = build_context(SYSTEM_PROMPT, chat_history)

    response = model.generate_content(context)
    reply = response.text

    # Weak response fallback
    if not reply or len(reply.strip()) < 10:
        print("Bot: I’m not fully sure. Could you rephrase?")
        continue

    # Save bot response
    chat_history = add_message(chat_history, "Bot", reply)

    print("Bot:", reply)