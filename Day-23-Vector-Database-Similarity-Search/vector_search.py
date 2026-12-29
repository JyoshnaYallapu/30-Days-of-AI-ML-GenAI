
# Day 23 - Vector Databases and Similarity Search

import os
import chromadb
from dotenv import load_dotenv
from google import genai
from google.genai import types

# 1. Load API key
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY not found in .env file.")

# 2. Initialize Gemini client
gemini_client = genai.Client(api_key=api_key)

# 3. Initialize persistent ChromaDB client
chroma_client = chromadb.PersistentClient(
    path="./chroma_storage"
)

# 4. Create or access a collection
collection = chroma_client.get_or_create_collection(
    name="ai_knowledge",
    metadata={"hnsw:space": "cosine"}
)

# 5. Sample documents to store
documents = [
    "Python is a popular programming language used in AI development.",
    "Machine Learning enables computers to learn patterns from data.",
    "Deep Learning uses neural networks with multiple layers.",
    "Natural Language Processing helps computers understand human language.",
    "Computer Vision enables machines to understand images and videos.",
    "Data Science involves collecting, analyzing and interpreting data."
]

document_ids = [
    "doc1", "doc2", "doc3",
    "doc4", "doc5", "doc6"
]

# 6. Generate document embeddings
document_response = gemini_client.models.embed_content(
    model="gemini-embedding-001",
    contents=documents,
    config=types.EmbedContentConfig(
        task_type="RETRIEVAL_DOCUMENT"
    )
)

document_embeddings = [
    item.values for item in document_response.embeddings
]

# 7. Store documents, vectors and metadata
collection.upsert(
    ids=document_ids,
    documents=documents,
    embeddings=document_embeddings,
    metadatas=[
        {"category": "Programming"},
        {"category": "Machine Learning"},
        {"category": "Deep Learning"},
        {"category": "NLP"},
        {"category": "Computer Vision"},
        {"category": "Data Science"}
    ]
)

print("Documents stored successfully!")
print("Total documents:", collection.count())

# 8. Take a search query from the user
query = input("\nEnter your search query: ").strip()

if not query:
    print("Please enter a valid search query.")
else:

    # 9. Generate embedding for the query
    query_response = gemini_client.models.embed_content(
        model="gemini-embedding-001",
        contents=query,
        config=types.EmbedContentConfig(
            task_type="RETRIEVAL_QUERY"
        )
    )

    query_embedding = query_response.embeddings[0].values

    # 10. Search for similar vectors
    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=3,
        include=["documents", "metadatas", "distances"]
    )

    # 11. Display retrieved documents
    print("\n========== SEARCH RESULTS ==========")

    for i in range(len(results["ids"][0])):

        document = results["documents"][0][i]
        metadata = results["metadatas"][0][i]
        distance = results["distances"][0][i]

        # For cosine distance, similarity = 1 - distance
        similarity = 1 - distance

        print(f"\nResult {i + 1}")
        print("Document:", document)
        print("Category:", metadata["category"])
        print("Similarity:", round(similarity, 4))

    print("\nSearch completed!")
