
# Day 21 – System Prompts, User Prompts and Conversation History

## Project: Chatbot with Session Memory

## Topics Covered

- System Prompts
- User Prompts
- Conversation History
- Chat Sessions
- Multi-turn Conversations
- Context Management
- Gemini API
- Python Functions
- Conditional Statements
- Exception Handling

## 1. System Prompt

A system prompt defines the role, behaviour
and instructions given to an AI model.

Example:

You are a helpful AI tutor.
Explain concepts in simple language.
Use practical examples.

## 2. User Prompt

A user prompt is the message or question
provided by the user to the chatbot.

Example:

Explain Machine Learning with an example.

## 3. Conversation History

Conversation history contains previous
messages exchanged between the user
and the chatbot.

It provides context for future responses.

Example:

User: My favourite programming language is Python.

Bot: That's great!

User: What is my favourite language?

Bot: Your favourite programming language is Python.

## 4. Chatbot Memory

A chatbot can use conversation history
to understand follow-up questions.

In this project, memory is maintained
within the current chat session.

Important:
- Memory is maintained during the session.
- It is not permanent storage.
- Starting a new session clears the previous context.
- This project does not save history to a database or file.

## 5. How the Chatbot Works

1. Load the API key.
2. Initialize the Gemini client.
3. Define a system prompt.
4. Configure system instructions.
5. Create a chat session.
6. Accept user prompts.
7. Send messages to the model.
8. Use conversation history for context.
9. Display responses.
10. Allow history viewing and clearing.

## 6. Important Functions

- GenerateContentConfig():
  Configures model instructions.

- client.chats.create():
  Creates a chat session.

- chat.send_message():
  Sends a user message and receives a response.

- chat.get_history():
  Retrieves conversation history.

## 7. Chatbot Commands

- /history: Displays conversation history.
- /clear: Starts a fresh chat session.
- exit: Ends the chatbot.

## 8. Practical Implementation

Built a command-line chatbot using Python
and the Gemini API.

Features:
- Custom system instructions
- User prompts
- Multi-turn conversations
- Session-based conversation memory
- View conversation history
- Clear conversation history
- Exit command
- Basic error handling

## 9. Key Takeaways

- System prompts control chatbot behaviour.
- User prompts contain user instructions.
- Conversation history provides context.
- Chat sessions support multi-turn conversations.
- Session memory is different from permanent memory.
- Starting a new chat session resets its context.

## Tools & Libraries

- Python
- Google Gemini API
- Google Gen AI SDK
- python-dotenv
