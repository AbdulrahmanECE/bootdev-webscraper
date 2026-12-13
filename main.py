import sys
import time
import asyncio
from crawl import crawl_site_async
from json_report import write_json_report

async def main():
    print("Hello from webscraper!")

    if len(sys.argv) < 2:
        print("no website provided")
        print("usage: uv run main.py URL max_concurrency: int max_pages: int")
        sys.exit(1)
    elif len(sys.argv) > 4:
        print("too many arguments provided")
        sys.exit(1)

    base_url = sys.argv[1]
    max_concurrency = int(sys.argv[2]) if len(sys.argv) >= 3 else 1
    max_pages = int(sys.argv[3]) if len(sys.argv) == 4 else None
    print(f"starting crawl of: {base_url}")

    start = time.perf_counter()
    page_data = await crawl_site_async(base_url, max_concurrency, max_pages)
    elapsed = time.perf_counter() - start
    print(f"Finished in {elapsed:.2f} seconds")
    print(f"Found {len(page_data)} pages:")
    ''' 
    print("---------------------------------------------------------")
    for page in page_data.values():
        print(f"- {page['url']}: {len(page['outgoing_links'])} outgoing links")
    print("---------------------------------------------------------")
    '''

    write_json_report(page_data)

if __name__ == "__main__":
    asyncio.run(main())
