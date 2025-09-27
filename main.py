# main.py
from fastapi import FastAPI, HTTPException
from fastapi.responses import RedirectResponse
from pydantic import BaseModel, HttpUrl
from shortener import shorten_url, resolve_url, get_clicks

app = FastAPI(title="URL Shortener")

class ShortenRequest(BaseModel):
    url: HttpUrl

@app.get("/")
def root():
    return {"message": "URL Shortener running. Use POST /shorten or open /docs"}

@app.post("/shorten")
def create_short(req: ShortenRequest):
    short = shorten_url(req.url)
    return {"short_url": short}

@app.get("/r/{code}")
def redirect(code: str):
    long = resolve_url(code)
    if not long:
        raise HTTPException(status_code=404, detail="Short URL not found")
    return RedirectResponse(long)

@app.get("/stats/{code}")
def stats(code: str):
    return {"short_code": code, "clicks": get_clicks(code)}
