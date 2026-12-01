
from datetime import date
from decimal import Decimal

import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import Session
from sqlalchemy.pool import StaticPool

from src.database import Base
from src.models import User, Product, Sale

from src.queries import (
    get_sales_by_month,
    get_total_revenue,
    get_sales_with_manager_and_product,
    get_kpi_dashboard
)


@pytest.fixture
def session():
    engine = create_engine(
        "sqlite:///:memory:",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool
    )

    Base.metadata.create_all(engine)

    with Session(engine) as session:
        manager = User(
            username="manager1",
            email="manager@example.com",
            password_hash="test_hash",
            role="manager"
        )

        product = Product(
            name="Ноутбук",
            category="Электроника",
            price=1000
        )

        session.add_all([manager, product])
        session.flush()

        session.add_all([
            Sale(
                sale_date=date(2026, 1, 15),
                revenue=1000,
                cost=700,
                orders_count=5,
                manager_id=manager.id,
                product_id=product.id
            ),
            Sale(
                sale_date=date(2026, 1, 20),
                revenue=2000,
                cost=1100,
                orders_count=10,
                manager_id=manager.id,
                product_id=product.id
            ),
            Sale(
                sale_date=date(2026, 2, 1),
                revenue=500,
                cost=300,
                orders_count=2,
                manager_id=manager.id,
                product_id=product.id
            )
        ])

        session.commit()
        yield session

    engine.dispose()


# Тест 1. Продажи за месяц
def test_get_sales_by_month(session):
    sales = get_sales_by_month(session, "2026-01")

    assert len(sales) == 2
    assert sales[0].sale_date == date(2026, 1, 15)
    assert sales[1].sale_date == date(2026, 1, 20)


# Тест 2. Общая выручка
def test_get_total_revenue(session):
    result = get_total_revenue(session, "2026-01")

    assert result == Decimal("3000.00")
    assert get_total_revenue(
        session, "2026-03"
    ) == Decimal("0.00")


# Тест 3. Продажи с менеджерами и товарами
def test_get_sales_with_manager_and_product(session):
    result = get_sales_with_manager_and_product(
        session, "2026-01"
    )

    assert len(result) == 2
    assert result[0][1] == "manager1"
    assert result[0][2] == "Ноутбук"


# Тест 4. Расчёт KPI
def test_get_kpi_dashboard(session):
    result = get_kpi_dashboard(session, "2026-01")

    assert result["total_revenue"] == Decimal("3000.00")
    assert result["total_cost"] == Decimal("1800.00")
    assert result["total_orders"] == 15
    assert result["avg_check"] == Decimal("200.00")
    assert result["profitability"] == Decimal("40.00")
