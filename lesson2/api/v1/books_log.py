import uuid
from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session, select

from lesson2.core.security import get_current_user
from lesson2.models.book import Book

from ...database import get_session
from ...models.book_log import BookLog
from ...schemas.book_log import BookLogCreate, BookLogRead

router = APIRouter()

@router.post("/", response_model=BookLogRead)
def checkout_book(
    data: BookLogCreate, 
    session: Session = Depends(get_session), 
    user=Depends(get_current_user)
):
    book = session.get(Book, data.book_id)
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")
    if book.stock < 1:
        raise HTTPException(status_code=400, detail="Book out of stock")
    
    book.stock -= 1
    session.add(book)

    db_log = BookLog(user_id=user.id, book_id=data.book_id)
    session.add(db_log)
    session.commit()
    session.refresh(db_log)
    return db_log

@router.get("/", response_model=list[BookLogRead])
def get_logs(skip: int = 0, limit: int = 10, session: Session = Depends(get_session), user=Depends(get_current_user)):
    query = select(BookLog).where(BookLog.user_id == user.id)
    return session.exec(query.offset(skip).limit(limit)).all()

@router.delete("/{book_log_id}", status_code=204)
def return_book(book_log_id: uuid.UUID, session: Session = Depends(get_session), user=Depends(get_current_user)):
    db_log = session.exec(
        select(BookLog).where(BookLog.id == book_log_id, BookLog.user_id == user.id)
    ).first()
    if not db_log:
        raise HTTPException(status_code=404, detail="BookLog not found")
    
    book = session.get(Book, db_log.book_id)
    if book:
        book.stock += 1
        session.add(book)
    
    session.delete(db_log)
    session.commit()
