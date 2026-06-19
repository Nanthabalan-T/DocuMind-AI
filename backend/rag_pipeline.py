from pypdf import PdfReader
from database import save_query
from sentence_transformers import SentenceTransformer
from groq import Groq
from dotenv import load_dotenv
import faiss
import numpy as np
import os

# Load Environment Variables
load_dotenv("../.env")

# Groq Client
client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

# Read PDF
reader = PdfReader("../data/AWS Customer Agreement.pdf")

full_text = ""

for page in reader.pages:
    text = page.extract_text()

    if text:
        full_text += text + "\n"

# Chunking
chunk_size = 1000
overlap = 200

chunks = []

for i in range(0, len(full_text), chunk_size - overlap):
    chunks.append(full_text[i:i + chunk_size])

# Embedding Model
model = SentenceTransformer("all-MiniLM-L6-v2")

embeddings = model.encode(chunks)

# FAISS Index
index = faiss.IndexFlatL2(384)

index.add(
    np.array(
        embeddings,
        dtype="float32"
    )
)

def get_answer(question):

    # Question Embedding
    query_embedding = model.encode([question])

    # Search Similar Chunks
    distances, indices = index.search(
        np.array(query_embedding, dtype="float32"),
        k=3
    )

    # Retrieve Context
    context = ""

    for idx in indices[0]:
        context += chunks[idx] + "\n\n"

    # Prompt
    prompt = f"""
Answer the question ONLY using the provided context.

Context:
{context}

Question:
{question}

If the answer is not available in the context,
say 'Information not found in document.'
"""

    # Groq Response
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    answer = response.choices[0].message.content

    # Source Chunks
    source_chunks = []

    for idx in indices[0]:
        source_chunks.append(chunks[idx])

    # Save Query
    save_query(question, answer)

    return {
        "answer": answer,
        "sources": source_chunks
    }

# Testing
if __name__ == "__main__":

    question = "What are AWS payment terms?"

    result = get_answer(question)

    print("\nANSWER:\n")
    print(result["answer"])

    print("\nSOURCE CHUNKS:\n")

    for source in result["sources"]:
        print(source)
        print("-" * 50)