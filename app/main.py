from fastapi import FastAPI
from app.scanner import scan_domain

app = FastAPI(title="Scanner Service")

@app.get("/scan")
def scan(domain: str):
    return scan_domain(domain)