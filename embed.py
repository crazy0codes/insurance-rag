from sentence_transformers import SentenceTransformer

model = SentenceTransformer(
    "all-MiniLM-L6-v2"
)

text = """
Waiting period for diabetes and pre-existing diseases
"""

embedding = model.encode(text)

print(type(embedding))
print(len(embedding))
print(embedding[:5])


