from fastapi import FastAPI, HTTPException, Header, Request
from fastapi.responses import JSONResponse
from services.news_service import get_news
from services.ai_service import analyze_data
from utils.rate_limiter import limiter
from slowapi.errors import RateLimitExceeded
import os
from dotenv import load_dotenv

load_dotenv()

app = FastAPI()

app.state.limiter = limiter

@app.exception_handler(RateLimitExceeded)
def rate_limit_handler(request: Request, exc):
    return JSONResponse(status_code=429, content={"message": "Too many requests"})

API_KEY = os.getenv("API_KEY")

@app.get("/")
def home():
    return {"message": "API is running 🚀"}

@app.get("/analyze/{sector}")
@limiter.limit("5/minute")
async def analyze_sector(request: Request, sector: str, x_api_key: str = Header(None)):
    try:
        if x_api_key != API_KEY:
            raise HTTPException(status_code=401, detail="Unauthorized")

        news = get_news(sector)
        report = analyze_data(sector, news)

        return {"sector": sector, "report": report}

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))