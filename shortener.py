# shortener.py
import string, random
from store import url_store, clicks_store, lock, BASE_URL

def generate_short_code(length=6):
    chars = string.ascii_letters + string.digits
    return ''.join(random.choice(chars) for _ in range(length))

def shorten_url(long_url: str) -> str:
    # try to generate a unique code a few times
    for _ in range(10):
        code = generate_short_code()
        with lock:
            if code not in url_store:
                url_store[code] = long_url
                clicks_store[code] = 0
                return f"{BASE_URL}/r/{code}"
    # fallback: deterministic unique (rare)
    i = 0
    while True:
        code = f"{generate_short_code(4)}{i}"
        with lock:
            if code not in url_store:
                url_store[code] = long_url
                clicks_store[code] = 0
                return f"{BASE_URL}/r/{code}"
        i += 1

def resolve_url(code: str):
    with lock:
        long = url_store.get(code)
        if long:
            clicks_store[code] += 1
        return long

def get_clicks(code: str):
    return clicks_store.get(code, 0)
