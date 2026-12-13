import requests
import aiohttp
import asyncio
from urllib.parse import urlsplit, urljoin
from bs4 import BeautifulSoup, Tag
from typing import TypedDict

class PageData(TypedDict):
    url: str
    heading: str
    first_paragraph: str
    outgoing_links: list[str]
    image_urls: list[str]

class AsyncCrawler():
    def __init__(self, base_url, max_concurrency=1, max_pages=None):
        self.base_url = base_url
        self.base_domain = urlsplit(self.base_url).netloc 
        self.page_data = {}
        self.visited = set()
        self.lock = asyncio.Lock()
        self.max_concurrency = max_concurrency
        self.semaphore = asyncio.Semaphore(self.max_concurrency)
        self.session = None
        self.max_pages = max_pages
        self.should_stop = False
        self.all_tasks = set()
        

    async def __aenter__(self):
        self.session = aiohttp.ClientSession()
        return self

    async def __aexit__(self, exc_type, exc_val, exc_tb):
        await self.session.close()

    async def add_page_visit(self, normalized_url):
        if self.should_stop == True:
            return False

        async with self.lock:
            if normalized_url in self.visited:
                return False
            
            if len(self.visited) >= self.max_pages:
                self.should_stop = True
                print("Reached maximum number of pages to crawl.")
                return False
            
            else:
                self.visited.add(normalized_url)
                return True

    async def get_html(self, url):
        try:
            async with self.session.get(url) as resp:
                if 400 <= resp.status:
                    print("Status Error")
                    return None
                elif "text/html" not in resp.headers.get("Content-Type", ""):
                    print("Incorrect Header")
                    return None
                else:
                    html = await resp.text()
                    return html
        except Exception as e:
            print(f"Error: {e}")
            return None

    async def crawl_page(self, current_url: str | None) -> dict[str, PageData]:
        if self.should_stop == True:
            return
        try:  
            if current_url is None:
                current_url = self.base_url      

            if urlsplit(current_url).netloc != self.base_domain:
                return
            
            normalized_url = normalize_url(current_url)
            if await self.add_page_visit(normalized_url) == False:
                return

            async with self.semaphore:
                try: 
                    c_html = await self.get_html(current_url)
                    if c_html == None:
                        return
            
                except Exception as e:
                    print(f"get html failed: {e}:")
                    return  

            # dots = "." * ((len(self.page_data) % 5) + 1)
            # print(f"\rCrawling{dots:<5}", end="", flush=False)  
            # print(f"Crawling: {current_url}")

            
            data = extract_page_data(c_html, current_url)
            async with self.lock:
                self.page_data[normalized_url] = data
            links = data["outgoing_links"]
            tasks = []
            for link in links:
                task = asyncio.create_task(self.crawl_page(link))
                self.all_tasks.add(task)
                tasks.append(task)
            await asyncio.gather(*tasks)
        finally:
            self.all_tasks.discard(asyncio.current_task())
            
    async def crawl(self):
        await self.crawl_page(self.base_url)
        return self.page_data



async def crawl_site_async(base_url, max_concurrency=None, max_pages=None):
    async with AsyncCrawler(base_url, max_concurrency, max_pages) as crawler:
        return await crawler.crawl()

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

def get_urls_from_html(html, base_domain):
    soup = BeautifulSoup(html, 'html.parser')
    a_tag = soup.find_all("a")
    abs_url = []
    for tag in a_tag:
        if tag.get("href"):
            abs_url.append(urljoin(base_domain, tag.get("href")))
    return abs_url

def get_images_from_html(html, base_domain):
    soup = BeautifulSoup(html, 'html.parser')
    img_tag = soup.find_all("img")
    abs_url = []
    for tag in img_tag:
        if tag.get("src"):
            abs_url.append(urljoin(base_domain, tag.get("src")))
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
