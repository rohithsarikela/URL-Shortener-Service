import time

url_store = {}  # {short_code: {"url": str, "clicks": int, "created_at": float}}

def save_url_mapping(short_code, original_url):
    url_store[short_code] = {
        "url": original_url,
        "clicks": 0,
        "created_at": time.time()
    }

def get_original_url(short_code):
    return url_store.get(short_code)

def increment_clicks(short_code):
    if short_code in url_store:
        url_store[short_code]["clicks"] += 1

def get_stats(short_code):
    return url_store.get(short_code)