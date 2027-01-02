
# Day 27 – AI Agents, Tools and Function Calling

## Project: AI Student Assistant

## Topics Covered

- AI Agents
- Agent Architecture
- Tools
- Function Calling
- Tool Selection
- Structured Arguments
- Tool Execution
- Agent Loop
- Conversation History
- LangChain Agents

## 1. What is an AI Agent?

An AI Agent is an AI-powered system that
can understand a task, decide what action
to take and use available tools to complete it.

## 2. What are Tools?

Tools are functions or external services
that provide additional capabilities to an AI model.

Examples:

- Calculator
- Web Search
- Database
- File Search
- Weather API

## 3. What is Function Calling?

Function Calling allows an LLM to request
the execution of a predefined function.

The model identifies the appropriate tool
and provides the required arguments.

The application executes the function
and sends its result back to the model.

## 4. What is an Agent Loop?

The agent loop is the process through which
an agent interacts with tools.

1. Observe the user's request.
2. Understand the task.
3. Select an appropriate tool.
4. Execute the tool.
5. Receive the result.
6. Generate a final response.

## 5. Important LangChain Concepts

- @tool:
  Converts a Python function into a tool.

- create_agent():
  Creates an agent using a model and tools.

- tools:
  Specifies the functions available to the agent.

- system_prompt:
  Defines the agent's instructions.

- invoke():
  Executes the agent workflow.

## 6. Practical Implementation

Built an AI Student Assistant using
Python, LangChain and Google's Gemini model.

Available tools:

- Calculate Average
- Calculate Percentage
- Multiply Numbers

Features:

- Understands natural-language requests.
- Selects the appropriate tool.
- Executes Python functions.
- Uses tool results to generate responses.
- Maintains conversation history during a session.

## 7. How the Project Works

1. Load the Gemini API key.
2. Define Python functions.
3. Convert functions into LangChain tools.
4. Initialize the Gemini model.
5. Create an agent using create_agent().
6. Register the available tools.
7. Accept user questions.
8. Let the model select a suitable tool.
9. Execute the requested function.
10. Return the result to the model.
11. Display the final response.

## 8. Key Takeaways

- AI Agents can use tools to perform tasks.
- Tools extend the capabilities of LLMs.
- Function calling connects models with functions.
- The application executes requested functions.
- Agents can use tool results to formulate answers.
- Conversation history helps maintain context.

## Tools & Libraries

- Python
- LangChain
- Google Gemini API
- langchain-google-genai
- python-dotenv
