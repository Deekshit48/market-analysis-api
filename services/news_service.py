import requests
import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("NEWS_API_KEY")

def get_news(sector: str):
    url = f"https://newsapi.org/v2/everything?q={sector}&apiKey={API_KEY}"

    response = requests.get(url)

    if response.status_code != 200:
        return []

    data = response.json()

    articles = []

    for article in data.get("articles", [])[:5]:
        articles.append({
            "title": article.get("title"),
            "description": article.get("description")
        })

    return articles