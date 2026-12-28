
# Day 22 – Embeddings and Semantic Similarity

## Project: Generate and Compare Embeddings

## Topics Covered

- Text Embeddings
- Vectors
- Embedding Models
- Semantic Similarity
- Cosine Similarity
- Vector Representation
- NumPy
- Google Gemini Embedding API

## 1. What are Embeddings?

Embeddings are numerical representations of
text or other data in a vector space.

They help machine learning models understand
relationships and similarities between data.

## 2. What is a Vector?

A vector is an ordered list of numbers.

Example:

[0.21, 0.85, 0.43, 0.62]

An embedding model converts a sentence
into a numerical vector.

## 3. What is Semantic Similarity?

Semantic similarity measures how closely
two pieces of text are related in meaning.

Example:

"I love programming."

"I enjoy coding."

These sentences use different words
but have similar meanings.

## 4. What is Cosine Similarity?

Cosine similarity measures the similarity
between two vectors using the angle
between them.

Formula:

Cosine Similarity =
(A . B) / (||A|| * ||B||)

Interpretation:

- Closer to 1: More similar direction.
- Around 0: Little directional similarity.
- Closer to -1: Opposite direction.

Similarity scores are not probabilities.

## 5. How Embeddings Work

1. Provide text to an embedding model.
2. The model converts the text into a vector.
3. Store the generated embeddings.
4. Compare vectors using cosine similarity.
5. Identify the most similar sentences.

## 6. Practical Implementation

Generated embeddings for sample sentences
using Google's Gemini Embedding API.

Compared the generated vectors using
a custom cosine similarity function.

Identified the pair of sentences with
the highest similarity score.

## 7. Important Python Functions

- client.models.embed_content():
  Generates embeddings for input text.

- np.array():
  Converts embedding values into arrays.

- np.dot():
  Calculates the dot product.

- np.linalg.norm():
  Calculates vector magnitude.

- cosine_similarity():
  Compares two vectors.

## 8. Applications of Embeddings

- Semantic Search
- Recommendation Systems
- Document Search
- Duplicate Detection
- Question Answering
- Retrieval-Augmented Generation (RAG)

## 9. Key Takeaways

- Embeddings convert text into numerical vectors.
- Similar meanings can have similar vector representations.
- Cosine similarity compares vector directions.
- Embeddings help search by meaning rather than
  relying only on matching keywords.
- Embeddings are an important foundation for RAG.

## Tools & Libraries

- Python
- Google Gemini API
- Google Gen AI SDK
- NumPy
- python-dotenv
