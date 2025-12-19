from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase

db = create_engine('sqlite:///food-service.db', echo=True)

class Base(DeclarativeBase):
  pass
