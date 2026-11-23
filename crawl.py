import requests
from urllib.parse import urlsplit, urljoin
from bs4 import BeautifulSoup, Tag
from typing import TypedDict


class PageData(TypedDict):
    url: str
    heading: str
    first_paragraph: str
    outgoing_links: list[str]
    image_urls: list[str]

def normalize_url(url: str) -> str:
    split = urlsplit(url)
    normalized = split.netloc + split.path
    return normalized.rstrip("/").lower()

def get_heading_from_html(html: str) -> str:
    soup = BeautifulSoup(html, 'html.parser')
    h_tag = soup.find('h1') or soup.find('h2')
    return h_tag.get_text(strip=True) if isinstance(h_tag, Tag) else ""

def get_first_paragraph_from_html(html: str) -> str:
    soup = BeautifulSoup(html, "html.parser")
    main_tag = soup.find("main")
    p_tag = (main_tag.find("p") if isinstance(main_tag, Tag) else None) or soup.find("p")
    return p_tag.get_text(strip=True) if isinstance(p_tag, Tag) else ""

def get_urls_from_html(html, base_url):
    soup = BeautifulSoup(html, 'html.parser')
    a_tag = soup.find_all("a")
    abs_url = []
    for tag in a_tag:
        if tag.get("href"):
            abs_url.append(urljoin(base_url, tag.get("href")))
    return abs_url

def get_images_from_html(html, base_url):
    soup = BeautifulSoup(html, 'html.parser')
    img_tag = soup.find_all("img")
    abs_url = []
    for tag in img_tag:
        if tag.get("src"):
            abs_url.append(urljoin(base_url, tag.get("src")))
    return abs_url

def extract_page_data(html: str, page_url: str) -> PageData:
    url = page_url
    heading = get_heading_from_html(html)
    first_p = get_first_paragraph_from_html(html)
    links = get_urls_from_html(html, page_url)
    imgs = get_images_from_html(html, page_url)    
    return {
            "url": url,
            "heading": heading,
            "first_paragraph": first_p,
            "outgoing_links": links,
            "image_urls": imgs,
            }

def get_html(url):
    r = requests.get(url, headers={"User-Agent": "BootCrawler/1.0"}, timeout=10)
    if 400 <= r.status_code < 600:
        raise Exception("Error")
    elif "text/html" not in r.headers.get("Content-Type", ""):
        raise Exception("incorrect content type")
    else:
        return r.text

def crawl_page(    
        base_url: str,
        current_url: str | None = None,
        page_data: dict[str, PageData] | None = None,
        ) -> dict[str, PageData]:
    
    if current_url is None:
        current_url = base_url
    if page_data is None:
        page_data = {}       

    if urlsplit(current_url).netloc != urlsplit(base_url).netloc:
        return page_data
    
    normal_current = normalize_url(current_url)
    if normal_current in page_data:
        return page_data
    try: 
        c_html = get_html(current_url)
    except Exception as e:
        print(f"get html failed: {e}:")
        return page_data  

    dots = "." * ((len(page_data) % 5) + 1)
    print(f"\rCrawling{dots:<5}", end="", flush=True)  
     
    data = extract_page_data(c_html, current_url)
    page_data[normal_current] = data
    links = data["outgoing_links"]
    for link in links:
        crawl_page(base_url, link, page_data)
 
    return page_data
