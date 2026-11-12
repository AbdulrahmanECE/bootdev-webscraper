from urllib.parse import urlsplit
from bs4 import BeautifulSoup, Tag


def normalize_url(url: str) -> str:
    split = urlsplit(url)
    normalized = split.netloc + split.path
    return normalized

def get_heading_from_html(html: str) -> str:
    soup = BeautifulSoup(html, 'html.parser')
    h_tag = soup.find('h1') or soup.find('h2')
    return h_tag.get_text(strip=True) if isinstance(h_tag, Tag) else ""

def get_first_paragraph_from_html(html: str) -> str:
    soup = BeautifulSoup(html, 'html.parser')
    if soup.find('main') is not None:
        main_tag = soup.find('main')
        p_tag = main_tag.find('p')
    else:
        p_tag = soup.find('p')
    return p_tag.get_text(strip=True) if isinstance(p_tag, Tag) else ""