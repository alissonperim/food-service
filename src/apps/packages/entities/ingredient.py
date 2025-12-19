from apps.packages.entities.base_entity import BaseEntity

from enum import StrEnum, auto

from pydantic import BaseModel

class MeasureUnit(StrEnum):
  GRAMA = auto()
  UNITY = auto()

class IngredientDTO(BaseModel):
  name: str
  description: str | None = None
  purchase_price: float
  quantity_on_purchase_package: int
  quantity_used_on_product: float
  unit_of_measure: MeasureUnit
  barcode: str | None = None
  internal_code: str | None = None

class Ingredient(BaseEntity):
  name: str
  description: str | None = None
  purchase_price: float
  quantity_on_purchase_package: int
  quantity_used_on_product: float
  unit_of_measure: MeasureUnit
  barcode: str | None = None
