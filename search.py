import psycopg2
from sentence_transformers import SentenceTransformer

# Load embedding model
model = SentenceTransformer(
    "all-MiniLM-L6-v2"
)

# Your search query
query = "critical illness coverage"

# Convert query to embedding
query_embedding = model.encode(query)

# Convert embedding to pgvector format
vector_str = (
    "[" +
    ",".join(
        map(str, query_embedding.tolist())
    ) +
    "]"
)

# Connect to PostgreSQL
conn = psycopg2.connect(
    host="localhost",
    port=5433,
    database="postgres",
    user="postgres",
    password="postgres"
)

cur = conn.cursor()

# Search Top 5 similar chunks
cur.execute(
    """
    SELECT
        document_name,
        page_number,
        chunk_text,
        embedding <=> %s::vector AS distance
    FROM chunks
    ORDER BY distance
    LIMIT 5
    """,
    (vector_str,)
)

results = cur.fetchall()

print("\n")
print("=" * 80)
print(f"QUERY: {query}")
print("=" * 80)

for i, row in enumerate(results, start=1):

    document_name, page_number, chunk_text, distance = row

    print("\n")
    print("=" * 80)
    print(f"RESULT #{i}")
    print("=" * 80)

    print("Document :", document_name)
    print("Page     :", page_number)
    print("Distance :", round(distance, 4))

    print("\nPreview:\n")

    preview = chunk_text[:500]

    print(preview)

print("\nDone.")

cur.close()
conn.close()