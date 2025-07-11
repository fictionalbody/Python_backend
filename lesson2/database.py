from sqlmodel import Session, SQLModel, create_engine, select

from lesson2.models.user import User, UserRole

sqlite_file_name = "lesson2/database.db"
sqlite_url = f"sqlite:///{sqlite_file_name}"

engine = create_engine(sqlite_url, echo=True)


def create_db_and_tables():
    SQLModel.metadata.create_all(engine)


def get_session():
    with Session(engine) as session:
        yield session


def seed_users():
    users_to_create = [
        {"username": "admin", "password": "12345", "role": UserRole.ADMIN},
        {"username": "user", "password": "12345", "role": UserRole.USER},
    ]
    with Session(engine) as session:
        for u in users_to_create:
            statement = select(User).where(User.username == u["username"])
            result = session.exec(statement).first()
            if not result:
                user = User(
                    username=u["username"], password=u["password"], role=u["role"]
                )
                session.add(user)
        session.commit()
