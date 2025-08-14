import feedparser
import requests
from datetime import datetime
from typing import List, Dict
from models.news_model import NewsItem

class NewsIngestor:
    def __init__(self, rss_urls: List[str]):
        self.rss_urls = rss_urls
        
    def fetch_rss(self) -> List[Dict]:
        """Получение новостей из RSS"""
        all_news = []
        for url in self.rss_urls:
            try:
                feed = feedparser.parse(url)
                for entry in feed.entries:
                    news_item = {
                        'title': entry.title,
                        'summary': entry.summary,
                        'link': entry.link,
                        'published': entry.published,
                        'category': getattr(entry, 'category', ''),
                        'source': url
                    }
                    all_news.append(news_item)
            except Exception as e:
                print(f"Ошибка при парсинге {url}: {e}")
        return all_news
    
    def filter_news(self, news_list: List[Dict], categories: List[str]) -> List[Dict]:
        """Фильтрация новостей по категориям"""
        filtered = []
        for news in news_list:
            if any(cat.lower() in news['category'].lower() for cat in categories):
                filtered.append(news)
        return filtered