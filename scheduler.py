from apscheduler.schedulers.background import BackgroundScheduler
from fetch_news import get_ai_news
from kg_builder import create_news_node

def fetch_and_store():
    articles = get_ai_news()
    for article in articles[:10]:
        title = article.get("title", "No Title")
        source = article.get("source", {}).get("name", "Unknown")
        url = article.get("url", "")
        create_news_node(title, source, url)

def start_scheduler():
    scheduler = BackgroundScheduler()
    scheduler.add_job(fetch_and_store, 'interval', hours=24)
    scheduler.start()
