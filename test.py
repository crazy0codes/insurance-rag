import fitz
from pathlib import Path

total_pages = 0

for pdf in Path("data/brochures").glob("*.pdf"):
    try:
        doc = fitz.open(pdf)

        print(
            pdf.name,
            "| pages:",
            len(doc)
        )

        total_pages += len(doc)

    except Exception as e:
        print("Failed:", pdf.name)

print("\nTotal pages:", total_pages)