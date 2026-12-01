
from typing import TYPE_CHECKING

from sqlalchemy import String, Text, Boolean, text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from src.database import Base

if TYPE_CHECKING:
    from src.models.kpi import Kpi


class MetricSetting(Base):
    __tablename__ = "metric_settings"

    id: Mapped[int] = mapped_column(primary_key=True)

    metric_name: Mapped[str] = mapped_column(
        String(50), unique=True, nullable=False
    )

    formula: Mapped[str] = mapped_column(
        Text, nullable=False
    )

    is_active: Mapped[bool] = mapped_column(
        Boolean, nullable=False, server_default=text("1")
    )

    kpis: Mapped[list["Kpi"]] = relationship(
        back_populates="metric_setting"
    )

    def __repr__(self):
        return f"MetricSetting(id={self.id}, name={self.metric_name!r})"
