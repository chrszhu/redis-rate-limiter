from fastapi import FastAPI, Request, HTTPException
from app.rate_limiter import is_rate_limited

app = FastAPI()

@app.get("/data")
async def get_data(request: Request):
    user_id = request.headers.get("X-User-Id")
    if not user_id:
        raise HTTPException(status_code=400, detail="Missing X-User-Id header")
    if is_rate_limited(user_id):
        raise HTTPException(status_code=429, detail="Rate limit exceeded")
    return {"message": "Success!"}
