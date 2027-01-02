
# Day 27 - AI Agents, Tools and Function Calling
# Project: AI Student Assistant

import os
from dotenv import load_dotenv

from langchain.agents import create_agent
from langchain.tools import tool
from langchain_google_genai import ChatGoogleGenerativeAI


# 1. Load Gemini API key
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY not found in .env file.")


# 2. Define Tool 1 - Calculate Average
@tool
def calculate_average(numbers: list[float]) -> str:
    """Calculate the average of a list of student marks."""

    if not numbers:
        return "Please provide at least one number."

    average = sum(numbers) / len(numbers)

    return f"The average is {average:.2f}"


# 3. Define Tool 2 - Calculate Percentage
@tool
def calculate_percentage(
    obtained_marks: float,
    total_marks: float
) -> str:
    """Calculate percentage using obtained marks and total marks."""

    if total_marks <= 0:
        return "Total marks must be greater than zero."

    percentage = (obtained_marks / total_marks) * 100

    return f"The percentage is {percentage:.2f}%"


# 4. Define Tool 3 - Multiply Numbers
@tool
def multiply_numbers(a: float, b: float) -> str:
    """Multiply two numbers and return the result."""

    result = a * b

    return f"The multiplication result is {result}"


# 5. Initialize Gemini
model = ChatGoogleGenerativeAI(
    model="gemini-3.8-flash",
    google_api_key=api_key,
    temperature=0.2
)


# 6. Create the AI Agent
agent = create_agent(
    model=model,
    tools=[
        calculate_average,
        calculate_percentage,
        multiply_numbers
    ],
    system_prompt="""
    You are a helpful AI Student Assistant.

    You have access to tools for:
    1. Calculating average marks.
    2. Calculating percentage.
    3. Multiplying numbers.

    Instructions:
    - Understand the user's request.
    - Use the appropriate tool when a calculation
      matches one of the available tools.
    - Do not guess calculation results.
    - Explain the result in simple language.
    - If a required input is missing, ask the user.
    - For general questions, answer normally.
    """
)


# 7. Maintain conversation history
messages = []

print("\n====================================")
print("       AI STUDENT ASSISTANT")
print("       Powered by LangChain")
print("====================================")
print("Available tools:")
print("- Calculate average")
print("- Calculate percentage")
print("- Multiply numbers")
print("\nType 'exit' to quit.")


# 8. Chat loop
while True:

    question = input("\nYou: ").strip()

    if question.lower() == "exit":
        print("Assistant: Goodbye!")
        break

    if not question:
        print("Please enter a question.")
        continue

    try:

        # Add user question to conversation
        messages.append({
            "role": "user",
            "content": question
        })

        # 9. Execute the agent
        result = agent.invoke({
            "messages": messages
        })

        # Preserve conversation history
        messages = result["messages"]

        # 10. Display tools used
        for message in result["messages"]:

            tool_calls = getattr(message, "tool_calls", [])

            for call in tool_calls:
                print(
                    f"\n[Tool Selected: {call['name']}]"
                )
                print("[Arguments]:", call["args"])

        # 11. Display final response
        final_message = result["messages"][-1]

        print("\nAssistant:", final_message.content)

    except Exception as error:
        print("\nSomething went wrong:", error)

print("\nSession ended.")
