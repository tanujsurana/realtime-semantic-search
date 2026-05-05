import time
from fastapi import FastAPI, Query
from app.search_engine import SemanticSearchEngine
from app.cache import RedisCache

app = FastAPI(
    title="Real-Time Semantic Search Engine",
    description="Semantic search API using Sentence-BERT, FAISS, and Redis",
    version="1.0.0"
)

search_engine = SemanticSearchEngine()
cache = RedisCache()


@app.get("/health")
def health_check():
    return {"status": "ok"}


@app.get("/search")
def search(
    q: str = Query(..., description="Search query"),
    top_k: int = Query(3, description="Number of results")
):
    start_time = time.time()

    cache_key = f"search:{q}:{top_k}"

    cached_result = cache.get(cache_key)

    if cached_result:
        latency_ms = round((time.time() - start_time) * 1000, 2)

        return {
            "query": q,
            "cached": True,
            "latency_ms": latency_ms,
            "results": cached_result
        }

    results = search_engine.search(q, top_k)

    cache.set(cache_key, results)

    latency_ms = round((time.time() - start_time) * 1000, 2)

    return {
        "query": q,
        "cached": False,
        "latency_ms": latency_ms,
        "results": results
    }
