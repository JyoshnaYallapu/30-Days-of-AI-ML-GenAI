
# Day 22 - Embeddings and Semantic Similarity

import os
import numpy as np
from dotenv import load_dotenv
from google import genai
from google.genai import types

# 1. Load API key
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY not found in .env file.")

# 2. Initialize Gemini client
client = genai.Client(api_key=api_key)

# 3. Sample sentences
sentences = [
    "I love learning Artificial Intelligence.",
    "I enjoy studying AI and machine learning.",
    "Python is a popular programming language.",
    "The weather is cold today.",
    "I want to become an AI engineer."
]

# 4. Generate embeddings
response = client.models.embed_content(
    model="gemini-embedding-001",
    contents=sentences,
    config=types.EmbedContentConfig(
        task_type="SEMANTIC_SIMILARITY"
    )
)

# 5. Convert embeddings into NumPy arrays
embeddings = np.array([
    item.values for item in response.embeddings
])

print("Embedding generation completed!")
print("Number of sentences:", len(sentences))
print("Embedding dimensions:", embeddings.shape[1])

# 6. Define cosine similarity function
def cosine_similarity(vector_a, vector_b):

    dot_product = np.dot(vector_a, vector_b)

    norm_a = np.linalg.norm(vector_a)
    norm_b = np.linalg.norm(vector_b)

    if norm_a == 0 or norm_b == 0:
        return 0.0

    return dot_product / (norm_a * norm_b)


# 7. Compare every pair of sentences
print("\n========== SIMILARITY RESULTS ==========")

for i in range(len(sentences)):
    for j in range(i + 1, len(sentences)):

        score = cosine_similarity(
            embeddings[i],
            embeddings[j]
        )

        print(f"\nSentence 1: {sentences[i]}")
        print(f"Sentence 2: {sentences[j]}")
        print(f"Similarity Score: {score:.4f}")

# 8. Find the most similar pair
best_score = -float("inf")
best_pair = None

for i in range(len(sentences)):
    for j in range(i + 1, len(sentences)):

        score = cosine_similarity(
            embeddings[i],
            embeddings[j]
        )

        if score > best_score:
            best_score = score
            best_pair = (i, j)

print("\n========== MOST SIMILAR SENTENCES ==========")
print("Sentence 1:", sentences[best_pair[0]])
print("Sentence 2:", sentences[best_pair[1]])
print("Similarity:", round(best_score, 4))
