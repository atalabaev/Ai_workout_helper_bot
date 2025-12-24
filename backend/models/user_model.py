from sqlalchemy import Column, Integer, String, Float
from backend.db import Base


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    tg_id = Column(String, unique=True, index=True)

    age = Column(Integer)
    sex = Column(String)          # male / female
    height = Column(Integer)      # cm
    weight = Column(Float)        # kg
    goal = Column(String)         # похудение / набор / поддержание формы
