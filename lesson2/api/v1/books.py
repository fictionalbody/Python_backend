import uuid

from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session, select

from lesson2.core.security import get_current_user, require_admin
from lesson2.database import get_session
from lesson2.models.book import Book
from lesson2.schemas.book import BookCreate, BookPreview, BookRead

router = APIRouter()


@router.post("/", response_model=BookRead)
def create_book(
    book: BookCreate,
    session: Session = Depends(get_session),
    user=Depends(require_admin),
):
    statement = select(Book).where(
        (Book.title == book.title) & (Book.author == book.author)
    )
    db_book = session.exec(statement).first()

    if db_book:
        raise HTTPException(
            status_code=409, detail="Book with this title and author already exists"
        )

    db_book = Book(**book.model_dump())
    session.add(db_book)
    session.commit()
    session.refresh(db_book)
    return db_book


@router.get("/", response_model=list[BookPreview])
def get_books(
    skip: int = 0,
    limit: int = 10,
    title: str | None = None,
    session: Session = Depends(get_session),
    user=Depends(get_current_user),
):
    query = select(Book.id, Book.title)
    if title:
        query = query.where(Book.title == title)
    result = session.exec(query.offset(skip).limit(limit))

    return [BookPreview(id=id, title=title) for id, title in result]


@router.get("/{book_id}", response_model=BookRead)
def get_book(
    book_id: uuid.UUID,
    session: Session = Depends(get_session),
    user=Depends(get_current_user),
):
    book = session.get(Book, book_id)
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")
    return book
