
# Day 26 - LangChain Fundamentals
# Project: AI Learning Assistant

import os
from dotenv import load_dotenv

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser


# 1. Load API key
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY not found in .env file.")


# 2. Initialize Gemini through LangChain
model = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    api_key=api_key,
    temperature=0.3
)


# 3. Create a reusable prompt template
prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        "You are a helpful AI learning assistant. "
        "Explain technical topics in simple language "
        "with examples suitable for a beginner."
    ),
    (
        "human",
        "Explain the following topic: {topic}\n\n"
        "Include:\n"
        "1. Definition\n"
        "2. How it works\n"
        "3. A simple example\n"
        "4. Real-world applications\n"
        "5. Three important takeaways"
    )
])


# 4. Create an output parser
parser = StrOutputParser()


# 5. Connect components using a chain
chain = prompt | model | parser


# 6. Interact with the user
print("===================================")
print("       AI LEARNING ASSISTANT")
print("       Powered by LangChain")
print("===================================")

while True:

    topic = input("\nEnter a topic (or 'exit'): ").strip()

    if topic.lower() == "exit":
        print("Goodbye!")
        break

    if not topic:
        print("Please enter a topic.")
        continue

    try:

        print("\nGenerating explanation...\n")

        # 7. Invoke the complete chain
        response = chain.invoke({
            "topic": topic
        })

        print("========== AI EXPLANATION ==========")
        print(response)
        print("====================================")

    except Exception as error:
        print("Something went wrong:", error)
