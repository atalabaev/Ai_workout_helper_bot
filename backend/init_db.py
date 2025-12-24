import os
import sys

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.dirname(BASE_DIR)
sys.path.append(PROJECT_ROOT)

from backend.db import Base, engine, SessionLocal


from backend.models.user_model import User
from backend.models.food_model import Food
from backend.models.workout_model import WorkoutPlan, WorkoutExercise


def init_db():
    print(">>> Creating database tables...")
    Base.metadata.create_all(bind=engine)

    db = SessionLocal()

    print(">>> Inserting workout plans...")

    fullbody = WorkoutPlan(
        title="Full Body",
        type="fullbody",
        level="beginner",
        goal="поддержание формы",
        description="Тренировка всего тела 3 раза в неделю"
    )

    push_pull = WorkoutPlan(
        title="Push / Pull",
        type="push_pull",
        level="intermediate",
        goal="набор массы",
        description="Разделение жимовых и тяговых мышц"
    )

    db.add_all([fullbody, push_pull])
    db.commit()

    exercises = [
        WorkoutExercise(plan_id=1, name="Приседания", sets=3, reps=12),
        WorkoutExercise(plan_id=1, name="Жим гантелей", sets=3, reps=10),
        WorkoutExercise(plan_id=2, name="Жим лёжа", sets=4, reps=8),
        WorkoutExercise(plan_id=2, name="Тяга штанги", sets=4, reps=8),
    ]

    db.add_all(exercises)
    db.commit()
    db.close()

    print(">>> Database initialized successfully")


if __name__ == "__main__":
    init_db()
