from fastapi import FastAPI
from pydantic import BaseModel
from sentence_transformers import SentenceTransformer

import faiss
import numpy as np
import json

# =====================================================
# FASTAPI APP
# =====================================================

app = FastAPI()

# =====================================================
# LOAD EMBEDDING MODEL
# =====================================================

model = SentenceTransformer("all-MiniLM-L6-v2")

# =====================================================
# LOAD FAISS INDEX
# =====================================================

index = faiss.read_index("data/shl_index.faiss")

# =====================================================
# LOAD DOCUMENTS
# =====================================================

with open("data/documents.json", "r", encoding="utf-8") as f:
    documents = json.load(f)

# =====================================================
# LOAD SHL CATALOG
# =====================================================

with open("data/shl_catalog.json", "r", encoding="utf-8") as f:
    catalog = json.load(f)

# =====================================================
# REQUEST MODELS
# =====================================================

class Message(BaseModel):
    role: str
    content: str


class ChatRequest(BaseModel):
    messages: list[Message]

# =====================================================
# HEALTH ENDPOINT
# =====================================================

@app.get("/health")
def health():

    return {
        "status": "ok"
    }

# =====================================================
# KEYWORD BOOSTING
# =====================================================

def keyword_score(query, text):

    query_words = query.lower().split()

    text = text.lower()

    score = 0

    for word in query_words:

        if word in text:
            score += 1

    return score

# =====================================================
# GENERATE EXPLANATION
# =====================================================

def generate_reason(name, query):

    query = query.lower()

    if "software" in query or "developer" in query:
        return (
            f"{name} is useful for evaluating technical "
            f"and problem-solving capabilities required "
            f"for software engineering roles."
        )

    elif "leadership" in query:
        return (
            f"{name} helps measure leadership potential, "
            f"decision-making, and workplace behavior."
        )

    elif "sales" in query:
        return (
            f"{name} is relevant for assessing communication "
            f"and customer interaction skills."
        )

    elif "compare" in query:
        return (
            f"{name} is included because it matches the "
            f"requested comparison scenario."
        )

    else:
        return (
            f"{name} is relevant based on the hiring "
            f"requirements provided in the query."
        )

# =====================================================
# CHAT ENDPOINT
# =====================================================

@app.post("/chat")
def chat(request: ChatRequest):

    # -------------------------------------------------
    # GET USER MESSAGES
    # -------------------------------------------------

    user_messages = []

    for msg in request.messages:

        if msg.role == "user":

            user_messages.append(msg.content)

    # -------------------------------------------------
    # COMBINE CONVERSATION
    # -------------------------------------------------

    full_conversation = " ".join(user_messages)

    query = full_conversation.lower()

    # -------------------------------------------------
    # CREATE EMBEDDING
    # -------------------------------------------------

    query_embedding = model.encode([query])

    query_embedding = np.array(query_embedding).astype("float32")

    # -------------------------------------------------
    # SEARCH FAISS
    # -------------------------------------------------

    distances, indices = index.search(query_embedding, 10)

    # -------------------------------------------------
    # BUILD RECOMMENDATIONS
    # -------------------------------------------------

    scored_results = []

    for idx in indices[0]:

        if idx < len(catalog):

            item = catalog[idx]

            searchable_text = (
                item["name"] + " " + item["url"]
            )

            boost = keyword_score(
                query,
                searchable_text
            )

            scored_results.append(
                (boost, item)
            )

    # -------------------------------------------------
    # SORT RESULTS
    # -------------------------------------------------

    scored_results.sort(
        key=lambda x: x[0],
        reverse=True
    )

    # -------------------------------------------------
    # FINAL RECOMMENDATIONS
    # -------------------------------------------------

    recommendations = []

    for score, item in scored_results[:5]:

        recommendation = {

            "name": item["name"],

            "url": item["url"],

            "test_type": "Assessment",

            "reason": generate_reason(
                item["name"],
                query
            )
        }

        recommendations.append(recommendation)

    # -------------------------------------------------
    # COMPARISON DETECTION
    # -------------------------------------------------

    comparison_keywords = [
        "compare",
        "difference",
        "vs",
        "versus"
    ]

    is_comparison = any(
        word in query
        for word in comparison_keywords
    )

    # -------------------------------------------------
    # RESPONSE MESSAGE
    # -------------------------------------------------

    if is_comparison:

        ai_reply = (
            "Here is a comparison of recommended "
            "SHL assessments for your hiring requirements."
        )

    else:

        ai_reply = (
            "Here are recommended SHL assessments "
            "based on your query."
        )

    # -------------------------------------------------
    # FINAL RESPONSE
    # -------------------------------------------------

    return {

        "reply": ai_reply,

        "recommendations": recommendations,

        "end_of_conversation": False
    }