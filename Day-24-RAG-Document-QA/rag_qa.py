
# Day 24 - RAG: Document Question Answering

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

# 3. Document path
PDF_PATH = "documents/knowledge.pdf"

if not os.path.exists(PDF_PATH):
    raise FileNotFoundError(
        "Place a PDF named knowledge.pdf inside documents/"
    )

# 4. Load and extract PDF text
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
    raise ValueError(
        "No extractable text found. This PDF may be scanned."
    )

print("PDF loaded successfully!")
print("Pages with text:", len(pages))


# 5. Split text into chunks
def create_chunks(text, chunk_size=1000, overlap=150):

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

print("Total chunks created:", len(all_chunks))


# 6. Initialize ChromaDB
chroma_client = chromadb.PersistentClient(
    path="./rag_database"
)

collection = chroma_client.get_or_create_collection(
    name="document_knowledge",
    metadata={"hnsw:space": "cosine"}
)


# 7. Generate embeddings for document chunks
embedding_response = client.models.embed_content(
    model=EMBEDDING_MODEL,
    contents=all_chunks,
    config=types.EmbedContentConfig(
        task_type="RETRIEVAL_DOCUMENT"
    )
)

document_embeddings = [
    item.values for item in embedding_response.embeddings
]


# 8. Store chunks, embeddings and page metadata
collection.upsert(
    ids=all_ids,
    documents=all_chunks,
    embeddings=document_embeddings,
    metadatas=all_metadata
)

print("Document chunks stored in ChromaDB!")


# 9. Ask questions continuously
print("\n========== PDF QUESTION ANSWERING ==========")
print("Ask questions about your PDF.")
print("Type 'exit' to quit.")

while True:

    question = input("\nYou: ").strip()

    if question.lower() == "exit":
        print("Bot: Goodbye!")
        break

    if not question:
        print("Bot: Please enter a question.")
        continue

    try:

        # 10. Generate query embedding
        query_response = client.models.embed_content(
            model=EMBEDDING_MODEL,
            contents=question,
            config=types.EmbedContentConfig(
                task_type="RETRIEVAL_QUERY"
            )
        )

        query_embedding = query_response.embeddings[0].values

        # 11. Retrieve relevant chunks
        results = collection.query(
            query_embeddings=[query_embedding],
            n_results=min(3, collection.count()),
            include=["documents", "metadatas", "distances"]
        )

        retrieved_chunks = results["documents"][0]
        retrieved_metadata = results["metadatas"][0]

        # 12. Prepare context
        context_parts = []

        for chunk, metadata in zip(
            retrieved_chunks, retrieved_metadata
        ):
            context_parts.append(
                f"Page {metadata['page']}:\n{chunk}"
            )

        context = "\n\n".join(context_parts)

        # 13. Send retrieved context to Gemini
        prompt = f"""
You are a document question-answering assistant.

Answer the question using ONLY the information
provided in the document context below.

If the answer is not available in the context,
say: "I couldn't find this information in the document."

Do not invent facts.

DOCUMENT CONTEXT:
{context}

USER QUESTION:
{question}

Give a clear and simple answer.
"""

        response = client.models.generate_content(
            model=GENERATION_MODEL,
            contents=prompt
        )

        # 14. Display answer and source pages
        print("\nBot:", response.text)

        source_pages = sorted(set(
            metadata["page"]
            for metadata in retrieved_metadata
        ))

        print("Source pages:", source_pages)

    except Exception as error:
        print("\nSomething went wrong:", error)

print("\nRAG session ended.")
