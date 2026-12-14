from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models import Book
from app.schemas import BookCreate


def create_book(db: Session, data: BookCreate) -> Book:
    book = Book(**data.model_dump())

    db.add(book)
    db.commit()
    db.refresh(book)

    return book


def get_books(db: Session) -> list[Book]:
    return list(db.scalars(select(Book).order_by(Book.id)).all())


def get_book(db: Session, book_id: int) -> Book | None:
    return db.get(Book, book_id)


def update_book(
    db: Session, book: Book, data: BookCreate
) -> Book:

    for field, value in data.model_dump().items():
        setattr(book, field, value)

    db.commit()
    db.refresh(book)

    return book


def delete_book(db: Session, book: Book) -> None:
    db.delete(book)
    db.commit()