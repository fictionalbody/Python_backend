from contextlib import asynccontextmanager

import uvicorn
from fastapi import FastAPI

from lesson2.api.v1 import books, books_log
from lesson2.database import create_db_and_tables, seed_users


@asynccontextmanager
async def lifespan(app: FastAPI):
    create_db_and_tables()
    seed_users()
    yield


app = FastAPI(
    lifespan=lifespan,
    description="""
## Users

**Use basic credentials for testing**
- admin:12345
- user:12345
""",
    version="1.0.0",
)

app.include_router(books.router, prefix="/api/v1.0/books", tags=["books"])
app.include_router(books_log.router, prefix="/api/v1.0/books-log", tags=["books-log"])


def main():
    uvicorn.run("lesson2.server:app", host="127.0.0.1", port=8000, reload=True)


if __name__ == "__main__":
    main()
