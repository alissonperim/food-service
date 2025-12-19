from datetime import datetime
from apps.database.db import Base
from apps.packages.entities.ingredient import MeasureUnit
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import Boolean, DateTime, Uuid, DECIMAL, String, Integer, Float, Enum as SAEnum


class Ingredient(Base):
  __tablename__ =  "ingredients"

  id: Mapped[str] = mapped_column(Uuid, primary_key=True, index=True)
  name: Mapped[str] = mapped_column(String(200), nullable=False)
  description: Mapped[str | None] = mapped_column(String(200), nullable=True)
  purchase_price: Mapped[float] = mapped_column(DECIMAL(precision=2), nullable=False)
  quantity_on_purchase_package: Mapped[int] = mapped_column(Integer, nullable=False)
  quantity_used_on_product: Mapped[float] = mapped_column(Float, nullable=False)
  unit_of_measure: Mapped[MeasureUnit] = mapped_column(SAEnum(
    enums=MeasureUnit,
  ),
  nullable=True,
  default=None
  )
  barcode: Mapped[str] = mapped_column(String(80), unique=True, index=True, nullable=True)
  internal_code: Mapped[str] = mapped_column(String(80), unique=True, index=True)

  created_at: Mapped[datetime] = mapped_column(DateTime, nullable=False)
  updated_at: Mapped[datetime] = mapped_column(DateTime, nullable=False)
  deleted_at: Mapped[datetime | None] = mapped_column(DateTime, nullable=True)

  active: Mapped[bool] = mapped_column(Boolean, default=True)

  created_by: Mapped[str | None] = mapped_column(String, nullable=True)
  updated_by: Mapped[str | None] = mapped_column(String, nullable=True)
  deleted_by: Mapped[str | None] = mapped_column(String, nullable=True)
