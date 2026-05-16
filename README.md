# SHL Assessment Recommendation Agent

An AI-powered recommendation system that suggests relevant SHL assessments based on hiring requirements using semantic search and FastAPI.

---

# Features

- Semantic search using Sentence Transformers
- FAISS vector similarity search
- SHL assessment recommendation engine
- Comparison query support
- Natural language hiring queries
- FastAPI backend
- Swagger API testing interface
- Explainable recommendations

---

# Tech Stack

- Python
- FastAPI
- Sentence Transformers
- FAISS
- NumPy
- Uvicorn

---

# Project Structure

```bash
shl-assessment-agent/
│
├── app/
│   ├── main.py
│   └── __init__.py
│
├── data/
│   ├── shl_catalog.json
│   ├── documents.json
│   └── shl_index.faiss
│
├── scripts/
│   ├── scrape_shl.py
│   ├── build_index.py
│   └── search.py
│
├── requirements.txt
├── README.md
└── .env
```

---

# Installation

## Clone repository

```bash
git clone <your-github-url>
cd shl-assessment-agent
```

## Create virtual environment

```bash
python -m venv venv
```

## Activate virtual environment

### Windows

```bash
venv\Scripts\activate
```

### Mac/Linux

```bash
source venv/bin/activate
```

---

# Install dependencies

```bash
pip install -r requirements.txt
```

---

# Build FAISS Index

```bash
python scripts/build_index.py
```

---

# Run API Server

```bash
uvicorn app.main:app --reload
```

---

# API Documentation

Open:

```bash
http://127.0.0.1:8000/docs
```

---

# Example Query

```json
{
  "messages": [
    {
      "role": "user",
      "content": "Hiring backend software engineers with leadership skills"
    }
  ]
}
```

---

# Example Response

```json
{
  "reply": "Here are recommended SHL assessments based on your query.",
  "recommendations": [
    {
      "name": "Technical Skills",
      "url": "https://www.shl.com/",
      "test_type": "Assessment",
      "reason": "Useful for evaluating technical skills."
    }
  ],
  "end_of_conversation": false
}
```

---

# Supported Query Types

- Hiring recommendations
- Leadership assessment search
- Technical role assessment search
- Comparison queries
- Skills-based recommendations

---

# Future Improvements

- Frontend UI
- Gemini/OpenAI integration
- Advanced ranking system
- Better metadata filtering
- Deployment on Render

---

# Author

Sukanya Sharma