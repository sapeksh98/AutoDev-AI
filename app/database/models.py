import uuid

from sqlalchemy import Column
from sqlalchemy import String
from sqlalchemy import Text
from sqlalchemy import DateTime

from sqlalchemy.dialects.postgresql import JSONB

from sqlalchemy.sql import func

from app.database.database import Base


class Execution(Base):

    __tablename__ = "executions"

    id = Column(
        String,
        primary_key=True,
        default=lambda: str(uuid.uuid4())
    )

    repository = Column(Text)

    requirement = Column(Text)

    feasibility = Column(JSONB)

    risk = Column(JSONB)

    plan = Column(JSONB)

    validation = Column(JSONB)

    testing = Column(JSONB)

    git = Column(JSONB)

    created_at = Column(
        DateTime,
        server_default=func.now()
    )