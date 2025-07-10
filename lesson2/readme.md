## Installation

1. Install **Python >= 3.12**
2. Install **SQLite >= 3.45.1** (system-level)
3. Install uv (package manager):
    ```bash
    curl -LsSf https://astral.sh/uv/install.sh | sh
    ```

## Run the project
In root folder:
```bash
$ uv sync
$ uv run lesson2
```

## Test Users
    - admin:12345
    - user:12345
## System Design

### Entities
- users
    - id: uuid
    - username: string
    - password: string
    - role: 'admin' | 'user'

- books
    - id: uuid
    - title: string
    - author: string
    - stock: number

- books-log
    - id: uuid
    - user_id: uuid
    - book_id: uuid

### API
Base api url: `/api/v1 `  
Credentials: `Basic`  
Roles: `admin | user`

- /books (private)
    - POST (create book)
        - body: 
            - title
            - author
        - permisions
            - admin
    - GET (get books list)
        - query
            - skip = 0
            - limit = 10
            - author = None, 
            - title = None,

- /books/{book-id} (private)
    - GET (get book by id)

- /books-log (private)
    - POST (checkout a book)
        - body:
            - book_id
    - GET (get checked out books)
        - query
            - skip = 0
            - limit = 10

- /books-log/{book-log-id} (private)
    - DELETE (return a book)

## TODO
    - split on modules and layers
    - add services
    - add repositories
    - add enum fro roles
    - add signIn/signUp endpoints
