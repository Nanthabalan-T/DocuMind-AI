from pypdf import PdfReader

pdf_path = "../data/AWS Customer Agreement.pdf"

reader = PdfReader(pdf_path)

full_text = ""

for page in reader.pages:
    full_text += page.extract_text() + "\n"

print("Total Characters:", len(full_text))
chunk_size = 1000
overlap = 200

chunks = []

for i in range(0, len(full_text), chunk_size - overlap):
    chunk = full_text[i:i + chunk_size]
    chunks.append(chunk)

print("Total Chunks:", len(chunks))

print("\nFirst Chunk:\n")
print(chunks[0])