import requests
import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("NEWS_API_KEY")

def get_ai_news():
    url = f"https://newsapi.org/v2/everything?q=artificial+intelligence&sortBy=publishedAt&apiKey={API_KEY}"
    response = requests.get(url)
    data = response.json()
    return data.get("articles", [])
