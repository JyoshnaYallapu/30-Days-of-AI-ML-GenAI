
# Day 25 – RAG Improvements, Citations and Hallucinations

## Project: RAG with Source References

## Topics Covered

- RAG Improvements
- LLM Hallucinations
- Source Citations
- Grounded Generation
- Retrieval Relevance
- Cosine Distance
- Similarity Threshold
- Context Filtering
- Evidence-Based Answers
- Abstention

## 1. What are Hallucinations?

Hallucinations occur when an AI model
generates incorrect or unsupported information
that may sound convincing.

RAG can reduce hallucinations by providing
relevant external information as context,
but it cannot eliminate them completely.

## 2. What are Source Citations?

Source citations identify where retrieved
information came from.

In this project, PDF page numbers are stored
as metadata and displayed alongside answers.

## 3. What is Grounded Generation?

Grounded generation instructs an LLM to
answer using supplied document context
instead of relying on unsupported information.

## 4. What is Retrieval Relevance?

Retrieval relevance measures how useful
the retrieved chunks are for a question.

A similarity threshold can filter out
weakly related results.

However, similarity does not guarantee
that a chunk contains the correct answer.

## 5. What is Abstention?

Abstention means the chatbot refuses
to guess when it does not have sufficient
evidence to answer a question.

## 6. How the Project Works

1. Load a PDF document.
2. Extract page-wise text.
3. Divide the text into overlapping chunks.
4. Generate embeddings in batches.
5. Store chunks and page metadata.
6. Accept a user question.
7. Retrieve similar chunks.
8. Filter results using a distance threshold.
9. Generate an answer using retrieved context.
10. Display source pages and text excerpts.
11. Abstain when no results pass the threshold.

## 7. Practical Improvements

- Page-level source metadata
- Source references and excerpts
- Relevance filtering
- Grounded answer instructions
- Lower generation variability
- Insufficient-evidence handling
- Batched embedding generation

## 8. Important Takeaways

- RAG can reduce unsupported answers but
  does not guarantee factual accuracy.
- Citations help users verify information.
- Retrieved chunks should be relevant to the question.
- Similarity thresholds require testing and tuning.
- An AI system should admit when it lacks evidence.
- Source references should come from actual
  retrieved documents.

## Tools & Libraries

- Python
- PyPDF
- Google Gemini API
- Google Gen AI SDK
- ChromaDB
- python-dotenv
