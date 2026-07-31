from sqlalchemy.orm import DeclarativeBase, mapped_column, Mapped, sessionmaker
from sqlalchemy import create_engine
from config import get_settings


class Base(DeclarativeBase):
    email: Mapped[str] = mapped_column(primary_key=True)


settings = get_settings()

engine = create_engine(settings.DATABASE_URL)
SessionLocal = sessionmaker(bind=engine)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


class UserORM(Base):
    __tablename__ = "users"
    id: Mapped[str]
    name: Mapped[str]
    email: Mapped[str]
    password: Mapped[str]
