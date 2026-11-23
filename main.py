import sys
from crawl import crawl_page

def main():
    print("Hello from webscraper!")

    if len(sys.argv) < 2:
        print("no website provided")
        sys.exit(1)
    elif len(sys.argv) > 2:
        print("too many arguments provided")
        sys.exit(1)

    base_url = sys.argv[1]
    print(f"starting crawl of: {base_url}")

    page_data = crawl_page(base_url)
    print(f"Found {len(page_data)} pages:")
    print("---------------------------------------------------------")
    for page in page_data.values():
        print(f"- {page['url']}: {len(page['outgoing_links'])} outgoing links")
    print("---------------------------------------------------------")

if __name__ == "__main__":
    main()
