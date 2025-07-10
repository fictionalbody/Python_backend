from sqlmodel import SQLModel, Field
import uuid

class Book(SQLModel, table=True):
    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    title: str
    author: str
    stock: int = 1
