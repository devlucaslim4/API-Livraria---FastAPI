import json
import os
import random
from typing import Literal, Optional
from uuid import uuid4
from fastapi import FastAPI, HTTPException
from fastapi.encoders import jsonable_encoder
from pydantic import BaseModel, Field

app = FastAPI()


class Book(BaseModel):
    name: str
    price: float
    book_id: Optional[str] = Field(default_factory=lambda: uuid4().hex)
    genre: Literal["fiction", "non-fiction"]


BOOK_DATABASE = []
BOOKS_FILE = "books.json"

if os.path.exists(BOOKS_FILE):
    with open(BOOKS_FILE, "r", encoding="utf-8") as f:
        BOOK_DATABASE = json.load(f)


# / -> boas vindas
@app.get("/")
async def home():
    return {"message": "Welcome to my bookstore"}


# /list-books -> listar todos os livros
@app.get("/list-book")
async def list_books():
    return {"books": BOOK_DATABASE}


# /list-book-by-index/{index} -> listar um livro
@app.get("/list-book-by-index/{index}")
async def list_book_by_index(index: int):
    if index < 0 or index >= len(BOOK_DATABASE):
        raise HTTPException(
            status_code=404,
            detail="Index out of range"
        )

    return {"book": BOOK_DATABASE[index]}


# /get-random-book -> livro aleatório
@app.get("/get-random-book")
async def get_random_book():
    if not BOOK_DATABASE:
        raise HTTPException(
            status_code=404,
            detail="No books registered"
        )

    return {"book": random.choice(BOOK_DATABASE)}


# /add-book -> adicionar novo livro
@app.post("/add-book")
async def add_book(book: Book):
    book.book_id = uuid4().hex

    json_book = jsonable_encoder(book)

    BOOK_DATABASE.append(json_book)

    with open(BOOKS_FILE, "w", encoding="utf-8") as f:
        json.dump(
            BOOK_DATABASE,
            f,
            indent=4,
            ensure_ascii=False
        )

    return {
        "message": f"Book '{book.name}' was added successfully",
        "book": json_book
    }