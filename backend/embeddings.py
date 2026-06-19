from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")

sample_text = "AWS Customer Agreement"

embedding = model.encode(sample_text)

print("Embedding Dimension:", len(embedding))
print(embedding[:10])