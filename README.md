# URL Shortener Service

Simple URL shortener built with **FastAPI** (in-memory store).  
Implements: create short URLs, redirect to original URL, and track click counts.

## Features
- `POST /shorten` — Accepts a long URL and returns a short URL.
- `GET /r/{code}` — Redirects to the original URL (increments click count).
- `GET /stats/{code}` — Returns click count for a short code.
- No DB required (in-memory Python dict) — useful for demos / tests.

## Requirements
- Python 3.8+ (you mentioned Python 3.11)
- FastAPI, Uvicorn

## Install
```bash
# create & activate venv (Windows PowerShell)
python -m venv .venv
.venv\Scripts\Activate.ps1   # or: .venv\Scripts\activate

pip install --upgrade pip
pip install fastapi uvicorn
