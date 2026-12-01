
from datetime import date
from decimal import Decimal

from sqlalchemy import select, func
from sqlalchemy.orm import Session

from src.models import Sale, User, Product


def month_bounds(month):
    """Определение границ месяца."""
    start = date.fromisoformat(month + "-01")
    if start.month == 12:
        end = date(start.year + 1, 1, 1)
    else:
        end = date(start.year, start.month + 1, 1)
    return start, end


# Запрос 1. Продажи за месяц
def get_sales_by_month(session: Session, month: str):
    start, end = month_bounds(month)

    stmt = (
        select(Sale)
        .where(Sale.sale_date >= start, Sale.sale_date < end)
        .order_by(Sale.sale_date, Sale.id)
    )

    return session.execute(stmt).scalars().all()


# Запрос 2. Общая выручка за месяц
def get_total_revenue(session: Session, month: str):
    start, end = month_bounds(month)

    stmt = select(func.sum(Sale.revenue)).where(
        Sale.sale_date >= start,
        Sale.sale_date < end
    )

    return session.execute(stmt).scalar() or Decimal("0.00")


# Запрос 3. Продажи с менеджерами и товарами
def get_sales_with_manager_and_product(
    session: Session, month: str
):
    start, end = month_bounds(month)

    stmt = (
        select(Sale, User.username, Product.name)
        .join(User, Sale.manager_id == User.id)
        .join(Product, Sale.product_id == Product.id)
        .where(Sale.sale_date >= start, Sale.sale_date < end)
        .order_by(Sale.sale_date, Sale.id)
    )

    return session.execute(stmt).all()


# Запрос 4. Расчёт показателей KPI
def get_kpi_dashboard(session: Session, month: str):
    start, end = month_bounds(month)

    stmt = select(
        func.sum(Sale.revenue).label("total_revenue"),
        func.sum(Sale.cost).label("total_cost"),
        func.sum(Sale.orders_count).label("total_orders")
    ).where(
        Sale.sale_date >= start,
        Sale.sale_date < end
    )

    row = session.execute(stmt).one()

    revenue = row.total_revenue or Decimal("0.00")
    cost = row.total_cost or Decimal("0.00")
    orders = row.total_orders or 0

    avg_check = (
        revenue / orders if orders else Decimal("0.00")
    )

    profitability = (
        (revenue - cost) / revenue * 100
        if revenue > 0 else Decimal("0.00")
    )

    return {
        "total_revenue": revenue,
        "total_cost": cost,
        "total_orders": orders,
        "avg_check": avg_check.quantize(Decimal("0.01")),
        "profitability": profitability.quantize(
            Decimal("0.01")
        )
    }
