import requests
from bs4 import BeautifulSoup

HEADERS = {
    "User-Agent": "Mozilla/5.0"
}

def get_soup(url):
    try:
        response = requests.get(url, headers=HEADERS, timeout=10)
        response.raise_for_status()

        html = response.text
        return BeautifulSoup(html, "html.parser")

    except Exception as e:
        print(f"Erro ao acessar {url}: {e}")
        return None