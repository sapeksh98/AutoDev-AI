from app.database.database import SessionLocal
from app.database.models import Execution


class ExecutionCRUD:

    @staticmethod
    def save(state):

        db = SessionLocal()

        execution = Execution(

            repository=state["repository_url"],

            requirement=state["requirement"],

            feasibility=state["feasibility"],

            risk=state["risk"],

            plan=state["plan"],

            validation=state["validation"],

            testing=state["testing"],

            git=state["git"]

        )

        db.add(execution)

        db.commit()

        db.close()