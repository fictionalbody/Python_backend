from typing import Optional
import uuid
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlmodel import Session, select

from lesson2.core.security import get_current_user, require_admin
from ...database import get_session
from ...models.book import Book
from ...schemas.book import BookCreate, BookPreview, BookRead

router = APIRouter()

@router.post("/", response_model=BookRead)
def create_book(
    book: BookCreate, 
    session: Session = Depends(get_session), 
    user = Depends(require_admin)
):
    print(user)
    statement = select(Book).where(
        (Book.title == book.title) & (Book.author == book.author)
    )
    db_book = session.exec(statement).first()

    if db_book:
        db_book.stock += 1
    else:
        db_book = Book(**book.model_dump())
        session.add(db_book)

    session.commit()
    session.refresh(db_book)
    return db_book

@router.get("/", response_model=list[BookPreview])
def get_books(
    skip: int = 0, 
    limit: int = 10, 
    author: Optional[str] = None, 
    title: Optional[str] = None, 
    session: Session = Depends(get_session), 
    user=Depends(get_current_user)
):
    query = select(Book.id, Book.title)
    if title:
        query = query.where(Book.title == title)
    result = session.exec(query.offset(skip).limit(limit))

    return [BookPreview(id=row[0], title=row[1]) for row in result]

@router.get("/{book_id}", response_model=BookRead)
def get_book(
    book_id: uuid.UUID,
    session: Session = Depends(get_session),
    user=Depends(get_current_user)
):
    book = session.get(Book, book_id)
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")
    return book