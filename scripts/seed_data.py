
import random
from datetime import date, timedelta
from decimal import Decimal

from faker import Faker

from src.database import SessionLocal
from src.models import User, Product, Sale, MetricSetting


fake = Faker("ru_RU")


# Генерация пользователей
def seed_users(session, count=10):
    roles = ["director", "manager", "analyst", "admin"]
    users = []

    for i in range(count):
        user = User(
            username=fake.unique.user_name(),
            email=fake.unique.email(),
            password_hash=fake.sha256(),
            role=roles[i % len(roles)]
        )
        users.append(user)

    session.add_all(users)
    session.flush()

    return users


# Генерация товаров
def seed_products(session, count=20):
    categories = {
        "Электроника": ["Ноутбук", "Телефон", "Наушники"],
        "Одежда": ["Футболка", "Куртка", "Джинсы"],
        "Продукты": ["Кофе", "Чай", "Шоколад"],
        "Бытовая химия": ["Порошок", "Мыло", "Гель"],
        "Книги": ["Учебник", "Роман", "Справочник"]
    }

    products = []

    for i in range(count):
        category = random.choice(list(categories))

        product = Product(
            name=f"{random.choice(categories[category])} {i + 1}",
            category=category,
            price=Decimal(
                random.randint(10000, 1000000)
            ) / 100
        )

        products.append(product)

    session.add_all(products)
    session.flush()

    return products


# Генерация продаж
def seed_sales(session, users, products, count=500):
    managers = [
        user for user in users
        if user.role in ("manager", "director")
    ]

    sales = []
    start_date = date(2026, 1, 1)

    for _ in range(count):
        sale_date = start_date + timedelta(
            days=random.randint(0, 180)
        )

        revenue = Decimal(
            random.randint(100000, 10000000)
        ) / 100

        cost = (
            revenue * Decimal(random.randint(40, 90)) / 100
        ).quantize(Decimal("0.01"))

        sale = Sale(
            sale_date=sale_date,
            revenue=revenue,
            cost=cost,
            orders_count=random.randint(1, 20),
            manager_id=random.choice(managers).id,
            product_id=random.choice(products).id
        )

        sales.append(sale)

    session.add_all(sales)
    session.flush()

    return sales


# Настройки метрик
def seed_metric_settings(session):
    metrics = [
        MetricSetting(
            metric_name="revenue",
            formula="SUM(revenue)",
            is_active=True
        ),
        MetricSetting(
            metric_name="profitability",
            formula="(revenue - cost) / revenue * 100",
            is_active=True
        ),
        MetricSetting(
            metric_name="avg_check",
            formula="SUM(revenue) / SUM(orders_count)",
            is_active=True
        ),
        MetricSetting(
            metric_name="conversion",
            formula="orders_count / visits * 100",
            is_active=False
        )
    ]

    session.add_all(metrics)
    session.flush()

    return metrics


# Основная функция
def main():
    Faker.seed(42)
    random.seed(42)
    fake.unique.clear()

    with SessionLocal() as session:
        try:
            users = seed_users(session)
            products = seed_products(session)
            metrics = seed_metric_settings(session)
            sales = seed_sales(session, users, products)

            session.commit()

            print("База успешно заполнена!")
            print(f"Пользователей: {len(users)}")
            print(f"Товаров: {len(products)}")
            print(f"Продаж: {len(sales)}")
            print(f"Настроек метрик: {len(metrics)}")

        except Exception:
            session.rollback()
            raise


if __name__ == "__main__":
    main()
