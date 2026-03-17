from sqlalchemy import Column, Integer, String
from sqlalchemy.dialects.postgresql import UUID
from app.db.base import Base
from app.core.models.auditor import BaseAuditor

import uuid

class Book(Base, BaseAuditor):
    __tablename__ = "books"

    uuid = Column(UUID(as_uuid=True), 
                  primary_key=True, 
                  index=True,
                  default=uuid.uuid4
                  )
    title = Column(String, index=True, nullable=False)
    author = Column(String, index=True, nullable=False)
    published_year = Column(Integer, nullable=True)
