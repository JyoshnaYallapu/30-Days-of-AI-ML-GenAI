
# Day 21 - System Prompts, User Prompts and Chatbot Memory

import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

# 1. Load API key
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY not found in .env file.")

# 2. Initialize Gemini client
client = genai.Client(api_key=api_key)

MODEL = "gemini-3.8-flash"

# 3. Define the system prompt
SYSTEM_PROMPT = """
You are a friendly AI learning assistant.

Your job is to help students understand
Python, Artificial Intelligence and Machine Learning.

Follow these rules:
1. Explain concepts in simple language.
2. Give practical examples.
3. Keep answers clear and organized.
4. If a student is confused, explain step by step.
5. Do not give unnecessarily complicated answers.
"""

# 4. Configure system instructions
config = types.GenerateContentConfig(
    system_instruction=SYSTEM_PROMPT
)

# 5. Create a chat session
chat = client.chats.create(
    model=MODEL,
    config=config
)

def show_history():
    """Display conversation history."""
    history = chat.get_history()

    if not history:
        print("\nNo conversation history yet.")
        return

    print("\n========== CHAT HISTORY ==========")

    for message in history:
        role = message.role.upper()

        for part in message.parts:
            if part.text:
                print(f"\n{role}: {part.text}")

    print("\n==================================")

print("=" * 45)
print("       AI CHATBOT WITH MEMORY")
print("=" * 45)
print("Commands:")
print("/history - View conversation history")
print("/clear   - Clear conversation memory")
print("exit     - End chatbot")
print("=" * 45)

# 6. Continuous conversation
while True:

    user_message = input("\nYou: ").strip()

    if not user_message:
        print("Bot: Please enter a message.")
        continue

    if user_message.lower() == "exit":
        print("Bot: Goodbye!")
        break

    # View conversation history
    if user_message.lower() == "/history":
        show_history()
        continue

    # Clear history by creating a fresh chat session
    if user_message.lower() == "/clear":
        chat = client.chats.create(
            model=MODEL,
            config=config
        )
        print("Bot: Conversation history cleared!")
        continue

    try:
        # 7. Send user prompt
        response = chat.send_message(user_message)

        # 8. Display response
        print("\nBot:", response.text)

    except Exception as error:
        print("\nBot: Something went wrong.")
        print("Error:", error)

print("\nChat session ended.")
