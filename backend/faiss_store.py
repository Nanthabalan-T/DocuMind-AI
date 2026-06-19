from sentence_transformers import SentenceTransformer
from pypdf import PdfReader
import faiss
import numpy as np

pdf_path = "../data/AWS Customer Agreement.pdf"

reader = PdfReader(pdf_path)

full_text = ""

for page in reader.pages:
    full_text += page.extract_text() + "\n"

chunk_size = 1000
overlap = 200

chunks = []

for i in range(0, len(full_text), chunk_size - overlap):
    chunks.append(full_text[i:i + chunk_size])

print("Total Chunks:", len(chunks))

model = SentenceTransformer("all-MiniLM-L6-v2")

embeddings = model.encode(chunks)

print("Embeddings Shape:", embeddings.shape)
index = faiss.IndexFlatL2(384)

index.add(np.array(embeddings, dtype="float32"))

print("FAISS Index Size:", index.ntotal)
query = "What are AWS payment terms?"

query_embedding = model.encode([query])

distances, indices = index.search(
    np.array(query_embedding, dtype="float32"),
    k=3
)

print("Top Matching Chunks:")
print(indices)

for idx in indices[0]:
    print("\n------------------")
    print(chunks[idx][:500])