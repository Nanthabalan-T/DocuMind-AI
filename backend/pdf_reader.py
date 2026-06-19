from pypdf import PdfReader

pdf_path = "../data/AWS Customer Agreement.pdf"

reader = PdfReader(pdf_path)

print("Total Pages:", len(reader.pages))

first_page = reader.pages[0]

text = first_page.extract_text()

print("\nFirst Page Content:\n")
print(text[:1000])