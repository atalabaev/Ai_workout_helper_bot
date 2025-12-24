from fastapi import APIRouter
from backend.db import SessionLocal
from backend.models.user_model import User

router = APIRouter(
    prefix="/users",
    tags=["Users"]
)

@router.post("/create")
def create_user(
    tg_id: str,
    age: int,
    sex: str,
    height: int,
    weight: float,
    goal: str
):
    db = SessionLocal()

    user = User(
        tg_id=tg_id,
        age=age,
        sex=sex,
        height=height,
        weight=weight,
        goal=goal
    )

    db.add(user)
    db.commit()
    db.close()

    return {"status": "user created"}
