# Rate Limiter API using Redis

A small REST API that uses Redis for rate limiting, with a Postman collection to demonstrate and test the behavior.

## Features
- Rate limits each user (by `X-User-Id` header) to 10 requests per minute
- Uses Redis for atomic counting and TTL
- Includes a Postman collection for easy testing

## Folder Structure
```
rate-limiter-api/
│
├── app/
│   ├── main.py
│   └── rate_limiter.py
│
├── postman/
│   └── rate_limiter_collection.json
│
├── requirements.txt
└── README.md
```

## Quick Start
1. **Install dependencies:**
   ```sh
   pip install -r requirements.txt
   ```
2. **Start Redis:**
   - With Docker:
     ```sh
     docker run -p 6379:6379 redis
     ```
   - Or use your local Redis installation.
3. **Run the API:**
   ```sh
   uvicorn app.main:app --reload
   ```
4. **Test with Postman:**
   - Import the collection in `postman/rate_limiter_collection.json`
   - Send requests to `GET /data` with different `X-User-Id` headers

## API
- `GET /data` — Requires `X-User-Id` header. Returns 200 if under limit, 429 if exceeded.

## How it works
- Each request increments a Redis key: `rate_limit:{user_id}`
- The key expires after 60 seconds (window)
- If the count exceeds 10 in the window, further requests are blocked

## Extending
- Change the limit/window in `rate_limiter.py`
- Add more endpoints or authentication as needed

---

**For resume:**
- Shows Redis usage beyond caching
- Demonstrates API/middleware logic
- Easily extensible for interviews or system design
