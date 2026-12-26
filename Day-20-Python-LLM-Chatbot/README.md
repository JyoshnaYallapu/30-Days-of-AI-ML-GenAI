
# Day 20 – Python Integration with LLM APIs

## Project: Command-Line AI Chatbot

## Topics Covered

- Python Integration with LLM APIs
- Gemini API
- Chat Sessions
- Multi-turn Conversations
- Conversation History
- User Input and AI Responses
- While Loops
- Conditional Statements
- Exception Handling

## 1. What is an LLM-powered Chatbot?

An LLM-powered chatbot is an application
that communicates with users using a
Large Language Model.

It accepts user messages, sends them
to an LLM API and displays the generated
responses.

## 2. What is a Chat Session?

A chat session maintains the context
of an ongoing conversation.

It allows the model to use previous
messages when responding to new questions.

Example:

User: What is Python?

Bot: Python is a programming language.

User: What are its applications?

Bot: Python is used in AI, web development,
automation and data science.

The second question is understood
in the context of the first one.

## 3. What is Multi-turn Conversation?

A multi-turn conversation consists of
multiple exchanges between a user and
an AI chatbot.

Unlike a single API request, a chat session
can maintain conversation context
across multiple messages.

## 4. How the Chatbot Works

1. Load the API key from the .env file.
2. Initialize the Gemini API client.
3. Create a chat session.
4. Accept user input.
5. Send the message to Gemini.
6. Receive the generated response.
7. Display the response in the terminal.
8. Repeat until the user enters exit or quit.

## 5. Important Python Concepts

### While Loop

Keeps the chatbot running continuously
until an exit condition is reached.

### Conditional Statements

Checks whether the user entered an empty
message or wants to exit.

### Break Statement

Terminates the chatbot loop.

### Exception Handling

The try/except block handles errors
that may occur during API requests.

## 6. Important Gemini SDK Functions

- genai.Client(): Initializes the API client.
- client.chats.create(): Creates a chat session.
- chat.send_message(): Sends a message
  and receives the model's response.

## 7. Practical Implementation

Built a command-line chatbot using Python
and the Gemini API.

Features:

- Continuous user interaction
- AI-generated responses
- Multi-turn conversation context
- Empty input handling
- Exit command
- Basic API error handling

## 8. Key Takeaways

- Python can connect to LLMs through APIs.
- Chat sessions support multi-turn conversations.
- Conversation context helps answer follow-up questions.
- Loops allow continuous interaction.
- Exception handling helps manage API errors.
- API keys must remain private.

## Tools & Libraries

- Python
- Google Gemini API
- Google Gen AI SDK
- python-dotenv
