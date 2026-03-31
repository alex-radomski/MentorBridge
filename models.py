from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column


# SQLAlchemy models — represent database tables
class Base(DeclarativeBase):
    pass


class UserDB(Base):
    __tablename__ = "users"
    id: Mapped[str] = mapped_column(primary_key=True)
    first_name: Mapped[str] = mapped_column()


