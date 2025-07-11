import uuid

from pydantic import BaseModel


class BookCreate(BaseModel):
    title: str
    author: str


class BookPreview(BaseModel):
    id: uuid.UUID
    title: str


class BookRead(BookCreate):
    id: uuid.UUID
    stock: int
