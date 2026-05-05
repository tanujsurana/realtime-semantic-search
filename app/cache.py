import redis
import json

class RedisCache:
    def __init__(self):
        self.client = redis.Redis(
            host="localhost",
            port=6379,
            db=0,
            decode_responses=True
        )

    def get(self, key: str):
        value = self.client.get(key)
        if value:
            return json.loads(value)
        return None

    def set(self, key: str, value, ttl: int = 300):
        # ttl = time to live (seconds)
        self.client.setex(key, ttl, json.dumps(value))
