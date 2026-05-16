import json
import faiss
import numpy as np

from sentence_transformers import SentenceTransformer


# Load documents
with open("data/shl_catalog.json", "r", encoding="utf-8") as f:
    catalog = json.load(f)


# Load FAISS index
index = faiss.read_index("data/shl_index.faiss")


# Load embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")


# User query
query = input("Enter your query: ")


# Convert query into embedding
query_embedding = model.encode([query])

query_embedding = np.array(query_embedding).astype("float32")


# Search FAISS
k = 5

distances, indices = index.search(query_embedding, k)


print("\nTop Matches:\n")


for i in indices[0]:

    item = catalog[i]

    print("Name:", item["name"])
    print("URL:", item["url"])
    print("-" * 50)