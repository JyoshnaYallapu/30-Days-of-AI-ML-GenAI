
# Day 26 – LangChain Fundamentals

## Project: AI Learning Assistant

## Topics Covered

- LLM Orchestration
- LangChain
- LlamaIndex
- Prompt Templates
- Chat Models
- Output Parsers
- Chains
- LangChain Expression Language (LCEL)
- Component Integration

## 1. What is an Orchestration Framework?

An orchestration framework helps connect
different components of an AI application.

It organizes interactions between LLMs,
prompts, tools, data sources and other components.

## 2. What is LangChain?

LangChain is an open-source framework
for building applications powered by LLMs.

It provides reusable components for connecting
models, prompts, tools, retrievers and data sources.

## 3. LangChain vs LlamaIndex

LangChain is a general-purpose framework
for connecting LLM application components.

LlamaIndex focuses on connecting LLMs
with external data and building data-centric
applications such as RAG systems.

## 4. Important LangChain Components

### Chat Model

Connects an application to a conversational
Large Language Model.

### Prompt Template

Creates reusable prompts with placeholders
for dynamic user input.

### Document Loader

Loads information from external sources.

### Text Splitter

Divides large documents into smaller chunks.

### Embeddings

Converts text into numerical vectors.

### Vector Store

Stores and searches embeddings.

### Retriever

Finds relevant documents for a query.

### Chain

Connects multiple components into a workflow.

### Output Parser

Converts model output into a specific format.

## 5. What is LCEL?

LCEL stands for LangChain Expression Language.

It allows developers to connect components
using the pipe operator.

Example:

prompt | model | parser

The output of one component becomes
the input of the next component.

## 6. Practical Implementation

Built an AI Learning Assistant using
LangChain and Google's Gemini model.

Features:

- Accepts a topic from the user.
- Uses a reusable prompt template.
- Sends prompts to Gemini.
- Processes model responses.
- Displays structured explanations.

## 7. How the Project Works

1. Load the Gemini API key.
2. Initialize the Gemini chat model.
3. Create a prompt template.
4. Initialize an output parser.
5. Connect components using LCEL.
6. Accept a topic from the user.
7. Execute the chain using invoke().
8. Display the generated explanation.

## 8. Key Takeaways

- Orchestration frameworks connect AI components.
- LangChain helps organize LLM workflows.
- Prompt templates make prompts reusable.
- Chains connect multiple components.
- Output parsers process model responses.
- LCEL uses the pipe operator to connect components.
- LangChain can be used to build RAG applications.

## Tools & Libraries

- Python
- LangChain
- Google Gemini API
- langchain-google-genai
- python-dotenv
