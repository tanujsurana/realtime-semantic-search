import json
import faiss
import numpy as np
from app.embedder import Embedder

class SemanticSearchEngine:
    def __init__(self, data_path: str = "data/documents.json"):
        self.embedder = Embedder()
        self.documents = self.load_documents(data_path)

        texts = [
            doc["title"] + " " + doc["content"]
            for doc in self.documents
        ]

        self.embeddings = self.embedder.encode(texts)

        dimension = self.embeddings.shape[1]
        self.index = faiss.IndexFlatL2(dimension)
        self.index.add(self.embeddings)

    def load_documents(self, path):
        with open(path, "r") as file:
            return json.load(file)

    def search(self, query: str, top_k: int = 3):
        query_embedding = self.embedder.encode([query])

        distances, indices = self.index.search(query_embedding, top_k)

        results = []
        for distance, index in zip(distances[0], indices[0]):
            doc = self.documents[index]
            results.append({
                "id": doc["id"],
                "title": doc["title"],
                "content": doc["content"],
                "score": float(distance)
            })

        return results
