
# Day 25 - RAG Improvements, Citations and Hallucinations

import os
import chromadb
from pypdf import PdfReader
from dotenv import load_dotenv
from google import genai
from google.genai import types

# 1. Load API key
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY not found in .env file.")

# 2. Initialize Gemini
client = genai.Client(api_key=api_key)

EMBEDDING_MODEL = "gemini-embedding-001"
GENERATION_MODEL = "gemini-3.8-flash"

PDF_PATH = "documents/knowledge.pdf"

# 3. Retrieval settings
TOP_K = 3
MAX_COSINE_DISTANCE = 0.65
CHUNK_SIZE = 1000
CHUNK_OVERLAP = 150
BATCH_SIZE = 50

# 4. Load PDF
if not os.path.exists(PDF_PATH):
    raise FileNotFoundError(
        "Place knowledge.pdf inside the documents folder."
    )

reader = PdfReader(PDF_PATH)

pages = []

for page_number, page in enumerate(reader.pages, start=1):
    text = page.extract_text() or ""

    if text.strip():
        pages.append({
            "page": page_number,
            "text": text
        })

if not pages:
    raise ValueError("No extractable text found in this PDF.")

print("PDF loaded successfully!")


# 5. Create overlapping chunks
def create_chunks(text, chunk_size=CHUNK_SIZE,
                  overlap=CHUNK_OVERLAP):

    chunks = []
    start = 0

    while start < len(text):
        end = start + chunk_size
        chunk = text[start:end].strip()

        if chunk:
            chunks.append(chunk)

        if end >= len(text):
            break

        start = end - overlap

    return chunks


all_chunks = []
all_metadata = []
all_ids = []

for page in pages:

    page_chunks = create_chunks(page["text"])

    for index, chunk in enumerate(page_chunks):

        all_chunks.append(chunk)

        all_metadata.append({
            "page": page["page"]
        })

        all_ids.append(
            f"page_{page['page']}_chunk_{index}"
        )

print("Total chunks:", len(all_chunks))


# 6. Initialize a separate persistent database
chroma_client = chromadb.PersistentClient(
    path="./rag_citations_database"
)

collection = chroma_client.get_or_create_collection(
    name="document_citations",
    metadata={"hnsw:space": "cosine"}
)


# 7. Generate and store embeddings in batches
for start in range(0, len(all_chunks), BATCH_SIZE):

    end = start + BATCH_SIZE

    batch_chunks = all_chunks[start:end]
    batch_ids = all_ids[start:end]
    batch_metadata = all_metadata[start:end]

    embedding_response = client.models.embed_content(
        model=EMBEDDING_MODEL,
        contents=batch_chunks,
        config=types.EmbedContentConfig(
            task_type="RETRIEVAL_DOCUMENT"
        )
    )

    batch_embeddings = [
        item.values for item in embedding_response.embeddings
    ]

    collection.upsert(
        ids=batch_ids,
        documents=batch_chunks,
        embeddings=batch_embeddings,
        metadatas=batch_metadata
    )

print("Document embeddings stored successfully!")


# 8. Ask questions
print("\n========== RAG WITH SOURCE CITATIONS ==========")
print("Ask questions about your PDF.")
print("Type 'exit' to quit.")

while True:

    question = input("\nYou: ").strip()

    if question.lower() == "exit":
        print("Bot: Goodbye!")
        break

    if not question:
        print("Please enter a question.")
        continue

    try:

        # 9. Generate query embedding
        query_response = client.models.embed_content(
            model=EMBEDDING_MODEL,
            contents=question,
            config=types.EmbedContentConfig(
                task_type="RETRIEVAL_QUERY"
            )
        )

        query_embedding = query_response.embeddings[0].values

        # 10. Retrieve relevant chunks
        results = collection.query(
            query_embeddings=[query_embedding],
            n_results=min(TOP_K, collection.count()),
            include=[
                "documents",
                "metadatas",
                "distances"
            ]
        )

        retrieved_documents = results["documents"][0]
        retrieved_metadata = results["metadatas"][0]
        retrieved_distances = results["distances"][0]

        # 11. Filter weakly related results
        relevant_sources = []

        for document, metadata, distance in zip(
            retrieved_documents,
            retrieved_metadata,
            retrieved_distances
        ):

            if distance <= MAX_COSINE_DISTANCE:
                relevant_sources.append({
                    "text": document,
                    "page": metadata["page"],
                    "distance": distance
                })

        # 12. Abstain if no relevant sources
        if not relevant_sources:
            print(
                "\nBot: I couldn't find sufficiently relevant "
                "information in the document to answer that question."
            )
            print("Sources: No sufficiently relevant sources found.")
            continue

        # 13. Prepare context with source labels
        context_parts = []

        for index, source in enumerate(relevant_sources, start=1):

            context_parts.append(
                f"[Source {index} | Page {source['page']}]\n"
                f"{source['text']}"
            )

        context = "\n\n".join(context_parts)

        # 14. Generate a grounded answer
        prompt = f"""
You are a document question-answering assistant.

Answer the user's question using ONLY the
information in the document context below.

Rules:
1. Do not use outside knowledge.
2. Do not invent facts, figures or dates.
3. If the context does not contain the answer,
   clearly say that the information was not found.
4. If the evidence is incomplete or uncertain,
   explain that clearly.
5. Keep the answer simple and direct.
6. Do not invent page numbers or source references.

DOCUMENT CONTEXT:
{context}

USER QUESTION:
{question}

Provide an answer based only on the supplied context.
"""

        response = client.models.generate_content(
            model=GENERATION_MODEL,
            contents=prompt,
            config=types.GenerateContentConfig(
                temperature=0
            )
        )

        # 15. Display answer
        print("\n========== ANSWER ==========")
        print(response.text or "No answer was generated.")

        # 16. Display actual retrieved sources
        print("\n========== SOURCE REFERENCES ==========")

        seen_pages = set()

        for source in relevant_sources:

            page_number = source["page"]

            if page_number not in seen_pages:
                print(f"\nSource: Page {page_number}")
                seen_pages.add(page_number)

            print("Retrieved excerpt:")
            print(source["text"][:350].strip(), "...")
            print(
                "Cosine similarity:",
                round(1 - source["distance"], 4)
            )

        print("\n=======================================")

    except Exception as error:
        print("\nSomething went wrong:", error)

print("\nRAG session ended.")
