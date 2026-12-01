
from datetime import datetime
from typing import TYPE_CHECKING

from sqlalchemy import String, DateTime, CheckConstraint, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from src.database import Base

if TYPE_CHECKING:
    from src.models.sale import Sale
    from src.models.report import Report


class User(Base):
    __tablename__ = "users"

    __table_args__ = (
        CheckConstraint(
            "role IN ('director', 'manager', 'analyst', 'admin')",
            name="ck_users_role"
        ),
    )

    id: Mapped[int] = mapped_column(primary_key=True)

    username: Mapped[str] = mapped_column(
        String(50), unique=True, nullable=False
    )

    email: Mapped[str] = mapped_column(
        String(100), unique=True, nullable=False
    )

    password_hash: Mapped[str] = mapped_column(
        String(255), nullable=False
    )

    role: Mapped[str] = mapped_column(
        String(20), nullable=False
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime, nullable=False, server_default=func.now()
    )

    sales: Mapped[list["Sale"]] = relationship(
        back_populates="manager"
    )

    reports: Mapped[list["Report"]] = relationship(
        back_populates="creator"
    )

    def __repr__(self):
        return f"User(id={self.id}, username={self.username!r})"
