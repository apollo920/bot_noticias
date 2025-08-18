import requests
import feedparser
from config import NEW_API_KEY, RSS_PIAUI, RSS_BRASIL, RSS_MUNDO

def buscar_tecnologia():
    url = f"https://newsapi.org/v2/top-headlines?category=technology&language=en&apiKey={NEW_API_KEY}"
    resp = requests.get(url).json()
    noticias = []
    for artigo in resp.get("articles", [])[:5]:
        noticias.append(f"📰 {artigo['title']} - {artigo['url']}")
    return "\n".join(noticias) if noticias else "Sem notícias no momento."

def buscar_rss(url, limite=5):
    feed = feedparser.parse(url)
    noticias = []
    for entry in feed.entries[:limite]:
        noticias.append(f"📰 {entry.title} - {entry.link}")
    return "\n".join(noticias) if noticias else "Sem notícias no momento."

def buscar_noticias_gerais():
    return {
        "Piauí": buscar_rss(RSS_PIAUI),
        "Brasil": buscar_rss(RSS_BRASIL),
        "Mundo": buscar_rss(RSS_MUNDO)
    }
