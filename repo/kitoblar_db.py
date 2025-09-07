from pydantic_model import Book
from repo import engine, books
from sqlalchemy import insert, select, update, delete

def create_book(book: Book):
    with engine.connect() as conn:
        stmt = insert(books).values(
            title=book.title,
            author=book.author,
            year=book.year,
            price=book.price
        ).returning(books.c.id)
        res = conn.execute(stmt).scalar()
        conn.commit()
        return res


def get_book(book_id: int):
    with engine.connect() as conn:
        res = conn.execute(select(books).where(books.c.id == book_id)).first()
        return dict(res._mapping)



def get_all_books():
    with engine.connect() as conn:
        res = conn.execute(select(books))
        rows = res.fetchall()
        return [dict(row._mapping) for row in rows]



def update_book(book_id: int, book: Book):
    with engine.connect() as conn:
        data = book.model_dump()
        filtered = {k: v for k, v in data.items() if v is not None}
        stmt = update(books).values(**filtered).where(books.c.id == book_id)
        conn.execute(stmt)
        conn.commit()


def delete_book(book_id: int):
    with engine.connect() as conn:
        stmt = delete(books).where(books.c.id == book_id)
        conn.execute(stmt)
        conn.commit()
