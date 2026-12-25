
# Day 19 - First LLM API Call using Gemini

import os
from dotenv import load_dotenv
from google import genai

# 1. Load environment variables from .env
load_dotenv()

# 2. Read the API key securely
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError(
        "GEMINI_API_KEY not found. Check your .env file."
    )

# 3. Create Gemini API client
client = genai.Client(api_key=api_key)

# 4. Write a prompt
prompt = "Explain Artificial Intelligence in simple words with one example."

try:
    # 5. Send an API request
    response = client.models.generate_content(
        model="gemini-3.8-flash",
        contents=prompt
    )

    # 6. Display the API response
    print("\nYour Prompt:")
    print(prompt)

    print("\nGemini Response:")
    print(response.text)

except Exception as error:
    print("\nAPI request failed.")
    print("Error:", error)
