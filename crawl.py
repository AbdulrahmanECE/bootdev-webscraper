from urllib.parse import urlsplit


def normalize_url(url: str) -> str:
    split = urlsplit(url)
    normalized = split.netloc + split.path
    return normalized
