import uuid

from pydantic import BaseModel, ConfigDict


class BookLogCreate(BaseModel):
    book_id: uuid.UUID


class BookLogRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: uuid.UUID
    user_id: uuid.UUID
    book_id: uuid.UUID
