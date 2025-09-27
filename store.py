# store.py
from threading import Lock

url_store = {}       # short_code -> long_url
clicks_store = {}    # short_code -> hit count
lock = Lock()        # simple thread-safety
BASE_URL = "http://127.0.0.1:8000"
