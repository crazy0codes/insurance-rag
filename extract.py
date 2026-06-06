import fitz
from pathlib import Path


def chunk_text(text, chunk_size=400, overlap=50):
    words = text.split()

    chunks = []

    step = chunk_size - overlap

    for i in range(0, len(words), step):
        chunk = " ".join(words[i:i + chunk_size])

        if chunk.strip():
            chunks.append(chunk)

    return chunks


PDF_DIR = Path("data/pdfs")

total_pdfs = 0
total_pages = 0
total_chunks = 0
total_characters = 0

for pdf_path in PDF_DIR.glob("*.pdf"):

    try:
        print(f"\n{'=' * 60}")
        print(f"Processing: {pdf_path.name}")

        doc = fitz.open(pdf_path)

        all_text = []

        for page_num in range(len(doc)):
            text = doc[page_num].get_text()
            all_text.append(text)

        full_text = "\n".join(all_text)

        chunks = chunk_text(full_text)

        print(f"Pages      : {len(doc)}")
        print(f"Characters : {len(full_text)}")
        print(f"Chunks     : {len(chunks)}")

        total_pdfs += 1
        total_pages += len(doc)
        total_chunks += len(chunks)
        total_characters += len(full_text)

        doc.close()

    except Exception as e:
        print(f"FAILED: {pdf_path.name}")
        print(e)

print("\n")
print("=" * 60)
print("SUMMARY")
print("=" * 60)

print(f"PDFs        : {total_pdfs}")
print(f"Pages       : {total_pages}")
print(f"Characters  : {total_characters:,}")
print(f"Chunks      : {total_chunks:,}")