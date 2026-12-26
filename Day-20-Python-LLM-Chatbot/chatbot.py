
# Day 20 - Build a Command-Line AI Chatbot

import os
from dotenv import load_dotenv
from google import genai

# 1. Load environment variables
load_dotenv()

# 2. Read API key
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError(
        "GEMINI_API_KEY not found. Check your .env file."
    )

# 3. Initialize Gemini client
client = genai.Client(api_key=api_key)

# 4. Create a chat session
chat = client.chats.create(
    model="gemini-3.8-flash"
)

# 5. Display chatbot welcome message
print("=" * 45)
print("          MY AI CHATBOT")
print("=" * 45)
print("Ask me anything!")
print("Type 'exit' or 'quit' to end the chat.")
print("=" * 45)

# 6. Start continuous conversation
while True:

    user_message = input("\nYou: ").strip()

    # Check for empty input
    if not user_message:
        print("Bot: Please enter a message.")
        continue

    # Exit chatbot
    if user_message.lower() in ["exit", "quit"]:
        print("\nBot: Goodbye! Have a great day.")
        break

    try:
        # 7. Send message to the LLM
        response = chat.send_message(user_message)

        # 8. Display AI response
        print("\nBot:", response.text)

    except Exception as error:
        print("\nBot: Something went wrong.")
        print("Error:", error)

print("\nChat session ended.")
