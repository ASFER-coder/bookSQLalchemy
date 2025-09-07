from fastapi import APIRouter

from pydantic_model import Book
from repo import kitoblar_db

router = APIRouter()


@router.get("/books")
def get_books():
    return kitoblar_db.get_all_books()


@router.post("/books")
def create_book(book: Book):
    return kitoblar_db.create_book(book)


@router.get("/books/{book_id}")
def get_book(book_id: int):
    return kitoblar_db.get_book(book_id)

@router.put("/books/{book_id}")
def update_book(book_id: int, book: Book):
    kitoblar_db.update_book(book_id, book)
    return {"message": "Kitob muvaffaqiyatli yangilandi"}

@router.delete("/books/{book_id}")
def delete_book(book_id: int):
    kitoblar_db.delete_book(book_id)
    return {"message": "Kitob muvaffaqiyatli o'chirilidi"}