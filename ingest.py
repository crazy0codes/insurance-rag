import fitz
import psycopg2
from pathlib import Path
from sentence_transformers import SentenceTransformer


def chunk_text(text, chunk_size=400, overlap=50):
    words = text.split()

    chunks = []

    step = chunk_size - overlap

    for i in range(0, len(words), step):
        chunk = " ".join(words[i:i + chunk_size])

        if chunk.strip():
            chunks.append(chunk)

    return chunks


conn = psycopg2.connect(
    host="localhost",
    port=5433,
    database="postgres",
    user="postgres",
    password="postgres"
)

cur = conn.cursor()

model = SentenceTransformer(
    "all-MiniLM-L6-v2"
)

inserted = 0

pdf_files = []

pdf_files.extend(
    Path("data/pdfs").glob("*.pdf")
)

pdf_files.extend(
    Path("data/brochures").glob("*.pdf")
)

for pdf_path in pdf_files:
    print(f"Processing {pdf_path.name}")

    try:

        doc = fitz.open(pdf_path)

        all_text = []

        for page_num in range(len(doc)):
            all_text.append(
                doc[page_num].get_text()
            )

        full_text = "\n".join(all_text)

        chunks = chunk_text(full_text)

        for chunk in chunks:

            embedding = model.encode(chunk)

            cur.execute(
                """
                INSERT INTO chunks
                (
                    document_name,
                    page_number,
                    chunk_text,
                    embedding
                )
                VALUES
                (%s,%s,%s,%s)
                """,
                (
                    pdf_path.name,
                    0,
                    chunk,
                    embedding.tolist()
                )
            )

            inserted += 1

            if inserted % 10 == 0:
                conn.commit()
                print(f"Inserted {inserted}")

            # TEST MODE
            # if inserted >= 100:
            #     conn.commit()
            #     print("Inserted first 100 chunks")
            #     cur.close()
            #     conn.close()
            #     exit()

    except Exception as e:
        print("FAILED:", pdf_path.name)
        print(e)

conn.commit()

print("Done:", inserted)

cur.close()
conn.close()