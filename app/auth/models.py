import uuid

from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy import Column, String
from app.core.models.auditor import BaseAuditor
from app.db.base import Base

class User(Base, BaseAuditor):
    __tablename__ = "users"

    uuid = Column(
        UUID(as_uuid=True),
        primary_key=True,
        index=True,
        default=uuid.uuid4
    )
    username = Column(String, index=True, nullable=False, unique=True)
    password_hash = Column(String, nullable=False)
    email = Column(String, index=True, nullable=False, unique=True)
    full_name = Column(String, index=True, nullable=True)
