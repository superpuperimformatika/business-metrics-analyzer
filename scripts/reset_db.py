
from sqlalchemy import delete

from src.database import SessionLocal
from src.models import (
    Sale, User, Product, Kpi,
    Report, MetricSetting
)


def main():
    confirmation = input(
        "Удалить все данные из тестовой базы? (yes/no): "
    )

    if confirmation.lower() != "yes":
        print("Очистка отменена.")
        return

    with SessionLocal() as session:
        try:
            for model in (
                Kpi, Report, Sale,
                MetricSetting, Product, User
            ):
                session.execute(delete(model))

            session.commit()
            print("База данных успешно очищена!")

        except Exception:
            session.rollback()
            raise


if __name__ == "__main__":
    main()
