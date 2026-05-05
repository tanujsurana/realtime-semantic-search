# Real-Time Semantic Search Engine

A production-style semantic search API that retrieves relevant documents based on meaning instead of exact keyword matching. Built using Sentence-BERT, FAISS, Redis, and FastAPI.

---

## 🚀 Features

- Semantic search using embeddings (Sentence-BERT)
- Fast similarity search using FAISS
- REST API built with FastAPI
- Redis caching for repeated queries
- Latency tracking for performance comparison
- Dockerized for easy deployment

---

## 🧠 How It Works

1. Documents are loaded from a dataset (JSON).
2. Sentence-BERT converts documents into vector embeddings.
3. FAISS indexes these vectors for fast similarity search.
4. A user query is converted into an embedding.
5. FAISS returns the most similar documents.
6. Redis caches repeated queries to reduce latency.

---

## 🛠 Tech Stack

- Python
- FastAPI
- Sentence-Transformers (BERT)
- FAISS
- Redis
- Docker

---

## 📂 Project Structure

```
realtime-semantic-search/
│
├── app/
│ ├── main.py
│ ├── search_engine.py
│ ├── embedder.py
│ └── cache.py
│
├── data/
│ └── documents.json
│
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
└── README.md
```

---

## ▶️ Run Locally

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload