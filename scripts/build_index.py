import json
import numpy as np
import faiss

from sentence_transformers import SentenceTransformer


# Load catalog
with open("data/shl_catalog.json", "r", encoding="utf-8") as f:
    catalog = json.load(f)


# Create searchable text
search_texts = []

# Store clean structured documents
documents = []

for item in catalog:

    text = f"""
    Name: {item['name']}
    URL: {item['url']}
    Type: {item.get('test_type', 'Assessment')}
    """

    search_texts.append(text)

    # Store clean object
    documents.append({
        "name": item["name"],
        "url": item["url"],
        "test_type": item.get("test_type", "Assessment")
    })


print(f"Total documents: {len(documents)}")


# Load embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")


# Generate embeddings
embeddings = model.encode(search_texts)

print("Embedding shape:", embeddings.shape)


# Convert to numpy array
embeddings = np.array(embeddings).astype("float32")


# Create FAISS index
dimension = embeddings.shape[1]

index = faiss.IndexFlatL2(dimension)

index.add(embeddings)

print("FAISS index created successfully!")


# Save FAISS index
faiss.write_index(index, "data/shl_index.faiss")


# Save structured documents
with open("data/documents.json", "w", encoding="utf-8") as f:
    json.dump(documents, f, indent=4)


print("Index and documents saved successfully!")