from fastapi import FastAPI, Query, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional, Dict, Any
from faker import Faker
import random
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
import os

app = FastAPI(
    title="Fake Name & Address Generator API",
    version="1.0.0",
    description="Test verisi üretir (isim, adres, e-posta, telefon). Seed ve locale destekli.",
)

STATIC_DIR = os.path.join(os.path.dirname(__file__), "static")
app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")

@app.get("/demo", include_in_schema=False)
def demo():
    return FileResponse(os.path.join(STATIC_DIR, "index.html"))

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

SUPPORTED_FIELDS = {
    "id": lambda f: f.uuid4(),
    "name": lambda f: f.name(),
    "address": lambda f: f.address().replace("\n", ", "),
    "email": lambda f: f.email(),
    "phone": lambda f: f.phone_number(),
}
DEFAULT_FIELDS = ["id", "name", "address", "email", "phone"]

class GenerateResponse(BaseModel):
    count: int
    locale: str
    seed: Optional[int] = None
    data: List[Dict[str, Any]]

def build_faker(locale: str) -> Faker:
    try:
        return Faker(locale)
    except Exception:
        raise HTTPException(status_code=400, detail=f"Unsupported locale: {locale}")

def make_record(fake: Faker, fields: List[str]) -> Dict[str, Any]:
    rec = {}
    for field in fields:
        if field not in SUPPORTED_FIELDS:
            raise HTTPException(status_code=400, detail=f"Unsupported field: {field}")
        rec[field] = SUPPORTED_FIELDS[field](fake)
    return rec

@app.get("/v1/generate", response_model=GenerateResponse)
def generate(
    count: int = Query(1, ge=1, le=100, description="Kaç adet kayıt üretilecek (1-100)"),
    locale: str = Query("tr_TR", description="Faker locale (örn: tr_TR, en_US)"),
    seed: Optional[int] = Query(None, description="Aynı veriyi tekrar üretmek için seed"),
    fields: Optional[List[str]] = Query(None, description="Alanlar: id,name,address,email,phone"),
):
    fake = build_faker(locale)
    if seed is not None:
        Faker.seed(seed)
        random.seed(seed)

    selected_fields = fields or DEFAULT_FIELDS
    data = [make_record(fake, selected_fields) for _ in range(count)]

    return GenerateResponse(count=count, locale=locale, seed=seed, data=data)

@app.get("/", include_in_schema=False)
def root():
    return {
        "ok": True,
        "docs": "/docs",
        "demo": "/demo",
        "openapi": "/openapi.json",
    }
