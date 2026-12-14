from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app import crud
from app.database import get_db
from app.models import Book
from app.schemas import BookCreate, BookResponse


router = APIRouter(prefix="/books", tags=["Books"])

DBSession = Annotated[Session, Depends(get_db)]


def get_book_or_404(book_id: int, db: Session) -> Book:
    book = crud.get_book(db, book_id)

    if book is None:
        raise HTTPException(
            status_code=404,
            detail="Book not found",
        )

    return book


@router.post("", response_model=BookResponse, status_code=201)
def create_book(data: BookCreate, db: DBSession):
    return crud.create_book(db, data)


@router.get("", response_model=list[BookResponse])
def get_books(db: DBSession):
    return crud.get_books(db)


@router.get("/{book_id}", response_model=BookResponse)
def get_book(book_id: int, db: DBSession):
    return get_book_or_404(book_id, db)


@router.put("/{book_id}", response_model=BookResponse)
def update_book(book_id: int, data: BookCreate, db: DBSession):
    book = get_book_or_404(book_id, db)
    return crud.update_book(db, book, data)


@router.delete("/{book_id}", status_code=204)
def delete_book(book_id: int, db: DBSession):
    book = get_book_or_404(book_id, db)
    crud.delete_book(db, book)