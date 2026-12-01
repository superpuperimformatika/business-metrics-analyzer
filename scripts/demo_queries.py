
from src.database import SessionLocal

from src.queries import (
    get_sales_by_month,
    get_total_revenue,
    get_sales_with_manager_and_product,
    get_kpi_dashboard
)


def main():
    month = input("Введите месяц (YYYY-MM): ").strip()

    with SessionLocal() as session:

        print("\n1. ПРОДАЖИ ЗА МЕСЯЦ")

        sales = get_sales_by_month(session, month)
        print(f"Количество записей: {len(sales)}")

        for sale in sales[:5]:
            print(
                f"Дата: {sale.sale_date} | "
                f"Выручка: {sale.revenue:.2f} руб."
            )

        print("\n2. ОБЩАЯ ВЫРУЧКА")

        revenue = get_total_revenue(session, month)
        print(f"Выручка: {revenue:.2f} руб.")

        print("\n3. ПРОДАЖИ С МЕНЕДЖЕРАМИ И ТОВАРАМИ")

        rows = get_sales_with_manager_and_product(
            session, month
        )

        for sale, manager, product in rows[:5]:
            print(
                f"{sale.sale_date} | "
                f"Менеджер: {manager} | "
                f"Товар: {product} | "
                f"Выручка: {sale.revenue:.2f} руб."
            )

        print("\n4. ПОКАЗАТЕЛИ KPI")

        kpi = get_kpi_dashboard(session, month)

        print(f"Выручка: {kpi['total_revenue']:.2f} руб.")
        print(f"Затраты: {kpi['total_cost']:.2f} руб.")
        print(f"Количество заказов: {kpi['total_orders']}")
        print(f"Средний чек: {kpi['avg_check']:.2f} руб.")
        print(f"Рентабельность: {kpi['profitability']:.2f}%")


if __name__ == "__main__":
    main()
