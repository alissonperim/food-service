from datetime import datetime

from pydantic import BaseModel


class BaseEntity(BaseModel):
  id: str
  created_at: datetime
  updated_at: datetime
  deleted_at: datetime | None = None
  active: bool
  created_by: str | None = None
  updated_by: str | None = None
  deleted_by: str | None = None
