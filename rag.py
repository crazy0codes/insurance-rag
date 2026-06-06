import psycopg2
from sentence_transformers import SentenceTransformer
from google import genai
from dotenv import load_dotenv
import os

load_dotenv()

# Gemini
client = genai.Client(
    api_key=os.getenv("GOOGLE_API_KEY")
)

# Embedding model
model = SentenceTransformer(
    "all-MiniLM-L6-v2"
)

query = input("Ask a question: ")

query_embedding = model.encode(query)

vector_str = (
    "[" +
    ",".join(map(str, query_embedding.tolist()))
    + "]"
)

conn = psycopg2.connect(
    host="localhost",
    port=5433,
    database="postgres",
    user="postgres",
    password="postgres"
)

cur = conn.cursor()

cur.execute(
    """
    SELECT
        document_name,
        chunk_text
    FROM chunks
    ORDER BY embedding <=> %s::vector
    LIMIT 5
    """,
    (vector_str,)
)

results = cur.fetchall()

context = ""

sources = []


print("\nTOP DOCUMENTS\n")

for doc, chunk in results:
    print(doc)

for document_name, chunk_text in results:
    context += chunk_text + "\n\n"
    sources.append(document_name)

prompt = f"""
You are an insurance advisor.

Use the provided context to answer.

The documents include brochures, leaflets,
and policy information.

When a user asks for a recommendation:

- Compare the retrieved plans.
- Explain the benefits of each.
- Suggest the most suitable option based on the user's profile.
- State that the recommendation is based only on the available documents.

Context:
{context}

Question:
{query}
"""

response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents=prompt
)

print("\nANSWER\n")
print(response.text)

print("\nSOURCES\n")

for source in set(sources):
    print("-", source)

cur.close()
conn.close()