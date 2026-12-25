
# Day 19 – LLM APIs, API Keys and Environment Variables

## Topics Covered

- Application Programming Interface (API)
- LLM APIs
- API Requests and Responses
- API Keys
- Authentication
- Environment Variables
- .env Files
- python-dotenv
- HTTP Status Codes
- Secure API Key Management

## 1. What is an API?

API stands for Application Programming Interface.

It allows two software applications to communicate
with each other.

Example:

A Python application can send a prompt to an
LLM API and receive an AI-generated response.

## 2. What is an LLM API?

An LLM API allows applications to access
a Large Language Model through programmatic requests.

Instead of opening an AI website manually,
we can connect to a model directly from Python.

Applications:
- AI Chatbots
- Question Answering Systems
- Text Summarization
- Content Generation
- AI-powered applications

## 3. API Request and Response

### API Request

The information sent by an application
to an external service.

It can contain:
- Model name
- Prompt
- Configuration parameters

### API Response

The result returned by the API.

For an LLM, it usually contains
the generated text and other response information.

## 4. What is an API Key?

An API key is a credential used to authenticate
an application when accessing an API.

It helps the provider identify and control
API access.

Important:
- Keep API keys private.
- Never upload API keys to GitHub.
- Never share keys in public screenshots.
- Regenerate a key if it is exposed.

## 5. Environment Variables

Environment variables store configuration
values outside the Python source code.

They help keep sensitive information
separate from application logic.

Example:

GEMINI_API_KEY=your_api_key

Python:

import os

api_key = os.getenv("GEMINI_API_KEY")

## 6. What is a .env File?

A .env file stores environment variables
locally in key-value format.

Example:

GEMINI_API_KEY=your_api_key

The python-dotenv library loads these
variables into the environment.

Function:

load_dotenv()

## 7. Making an LLM API Call

Workflow:

1. Create an API key using Google AI Studio.
2. Store the key in a local .env file.
3. Install the required Python libraries.
4. Load environment variables.
5. Initialize the Gemini API client.
6. Write a prompt.
7. Send a request to the model.
8. Receive and display the response.

## 8. Practical Implementation

Created a Python application that connects
to the Gemini API.

The application:
- Loads the API key from a .env file.
- Initializes the Gemini client.
- Sends a text prompt.
- Receives a generated response.
- Displays the result in the terminal.

## 9. Important Python Functions

- load_dotenv(): Loads variables from a .env file.
- os.getenv(): Reads an environment variable.
- genai.Client(): Creates a Gemini API client.
- client.models.generate_content(): Sends a prompt
  and generates a model response.

## 10. HTTP Status Codes

Common API response codes:

- 200: Request successful.
- 400: Bad request.
- 401: Authentication failed.
- 403: Access forbidden.
- 404: Resource or model not found.
- 429: Rate limit or quota exceeded.
- 500: Internal server error.

## Key Takeaways

- APIs allow applications to communicate.
- LLM APIs connect Python applications to language models.
- API keys are used for authentication.
- Environment variables separate secrets from source code.
- .env files can store local configuration.
- API requests send prompts and API responses return results.
- API keys must never be committed to public repositories.

## Tools & Libraries

- Python
- Google Gemini API
- Google GenAI SDK
- python-dotenv
