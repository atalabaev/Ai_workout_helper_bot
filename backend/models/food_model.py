from sqlalchemy import Column, Integer, String, Float
from backend.db import Base


class Food(Base):
    __tablename__ = "foods"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)

    protein = Column(Float)
    fat = Column(Float)
    carbs = Column(Float)
    calories = Column(Float)
