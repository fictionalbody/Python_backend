from sqlmodel import SQLModel, Field
import uuid

class BookLog(SQLModel, table=True):
    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    user_id: uuid.UUID = Field(foreign_key="user.id")
    book_id: uuid.UUID = Field(foreign_key="book.id")
