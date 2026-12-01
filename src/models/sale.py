
from datetime import date
from decimal import Decimal
from typing import TYPE_CHECKING

from sqlalchemy import (
    Date,
    Numeric,
    Integer,
    ForeignKey,
    CheckConstraint,
    Index,
    text,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from src.database import Base

if TYPE_CHECKING:
    from src.models.user import User
    from src.models.product import Product


class Sale(Base):
    __tablename__ = "sales"

    __table_args__ = (
        CheckConstraint("revenue >= 0", name="ck_sales_revenue"),
        CheckConstraint("cost >= 0", name="ck_sales_cost"),
        CheckConstraint("orders_count > 0", name="ck_sales_orders_count"),
        Index("ix_sales_sale_date", "sale_date"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)

    sale_date: Mapped[date] = mapped_column(
        Date, nullable=False
    )

    revenue: Mapped[Decimal] = mapped_column(
        Numeric(12, 2), nullable=False
    )

    cost: Mapped[Decimal] = mapped_column(
        Numeric(12, 2), nullable=False
    )

    orders_count: Mapped[int] = mapped_column(
        Integer, nullable=False, server_default=text("1")
    )

    manager_id: Mapped[int] = mapped_column(
        ForeignKey("users.id"), nullable=False
    )

    product_id: Mapped[int] = mapped_column(
        ForeignKey("products.id"), nullable=False
    )

    manager: Mapped["User"] = relationship(
        back_populates="sales"
    )

    product: Mapped["Product"] = relationship(
        back_populates="sales"
    )

    def __repr__(self):
        return f"Sale(id={self.id}, date={self.sale_date})"
