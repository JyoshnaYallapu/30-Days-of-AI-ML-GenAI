
# Day 24 – RAG: Document Loading, Chunking, Retrieval and Generation

## Project: PDF Question Answering System

## Topics Covered

- Retrieval-Augmented Generation (RAG)
- Document Loading
- PDF Text Extraction
- Text Chunking
- Chunk Overlap
- Embeddings
- Vector Databases
- Similarity Search
- Information Retrieval
- Context-Based Generation

## 1. What is RAG?

RAG stands for Retrieval-Augmented Generation.

It is a technique that combines information
retrieval with Large Language Models.

It allows an LLM to generate answers using
relevant information retrieved from external
documents or knowledge sources.

## 2. Main Stages of RAG

### Document Loading

Reading external documents and extracting
their text for processing.

### Chunking

Dividing large documents into smaller
sections called chunks.

### Embedding Generation

Converting text chunks into numerical
vectors using an embedding model.

### Retrieval

Finding the most relevant chunks based
on a user's question.

### Generation

Providing retrieved context to an LLM
to generate a natural-language answer.

## 3. What is Chunk Overlap?

Chunk overlap is the repeated portion
of text shared between consecutive chunks.

It helps preserve context when information
is divided into smaller sections.

## 4. How the Project Works

1. Load a PDF document.
2. Extract text from its pages.
3. Divide the extracted text into chunks.
4. Generate embeddings for the chunks.
5. Store chunks and vectors in ChromaDB.
6. Accept a user question.
7. Generate an embedding for the question.
8. Retrieve the most relevant chunks.
9. Send the retrieved context to Gemini.
10. Generate an answer based on the document.

## 5. Important Functions

- PdfReader():
  Opens and reads PDF files.

- extract_text():
  Extracts text from PDF pages.

- create_chunks():
  Splits text into smaller sections.

- embed_content():
  Generates numerical embeddings.

- collection.upsert():
  Stores documents and embeddings.

- collection.query():
  Retrieves relevant document chunks.

- generate_content():
  Generates an answer using retrieved context.

## 6. Practical Implementation

Built a PDF Question Answering System
using Python, Gemini and ChromaDB.

Features:

- PDF document loading
- Text extraction
- Text chunking with overlap
- Embedding generation
- Persistent vector storage
- Similarity-based retrieval
- Context-based answer generation
- Source page references

## 7. Applications of RAG

- PDF Question Answering
- College Knowledge Assistants
- Customer Support Chatbots
- Document Search
- Research Assistants
- Enterprise Knowledge Systems

## 8. Key Takeaways

- RAG connects LLMs with external information.
- Chunking makes large documents easier to search.
- Embeddings represent the meaning of text.
- Vector databases store and retrieve embeddings.
- Retrieval selects relevant document context.
- Generation uses the retrieved context to answer questions.
- RAG can help reduce unsupported answers,
  but does not guarantee factual accuracy.

## Tools & Libraries

- Python
- PyPDF
- Google Gemini API
- Google Gen AI SDK
- ChromaDB
- python-dotenv
