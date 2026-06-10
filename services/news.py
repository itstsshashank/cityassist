import requests
import xml.etree.ElementTree as ET
from urllib.parse import quote_plus

def get_news(city, limit=5):
    url = f"https://news.google.com/rss/search?q={quote_plus(city + ' local news')}&hl=en-IN&gl=IN&ceid=IN:en"
    try:
        r = requests.get(url, timeout=4, headers={"User-Agent": "Mozilla/5.0"})
        r.raise_for_status()
        root = ET.fromstring(r.content)
        items = root.findall(".//item")
        out = []
        for item in items[:limit]:
            src = item.find("source")
            out.append({
                "title": item.findtext("title", "Untitled"),
                "url": item.findtext("link", ""),
                "source": src.text if src is not None else "Google News",
                "date": item.findtext("pubDate", ""),
            })
        return out
    except Exception:
        return []
