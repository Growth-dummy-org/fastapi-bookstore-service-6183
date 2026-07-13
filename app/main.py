from fastapi import FastAPI

from . import store
from .models import Bookstore

# build variant 3
app = FastAPI(title="Bookstore service", version="0.1.3")


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/bookstores")
def search(name: str = ""):
    return store.find_by_name(name)


@app.post("/bookstores")
def create(item: Bookstore):
    store.add(item.name)
    return item
