import redis

r = redis.Redis(host="localhost", port=6379, db=0, decode_responses=True)

def is_rate_limited(user_id, limit=10, window=60):
    key = f"rate_limit:{user_id}"
    current = r.get(key)
    if current is None:
        r.set(key, 1, ex=window)
        return False
    current = int(current)
    if current >= limit:
        return True
    r.incr(key)
    return False
