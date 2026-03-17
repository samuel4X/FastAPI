from sqlalchemy import Column, DateTime, Boolean
from datetime import datetime, timezone


class BaseAuditor:

    created_at = Column(
        DateTime(timezone=True), 
        default= lambda: datetime.now(timezone.utc), 
        nullable=False
    )

    updated_at = Column(
        DateTime(timezone=True),
        default= lambda: datetime.now(timezone.utc),
        onupdate=lambda: datetime.now(timezone.utc),
        nullable=False
    )

    deleted_at = Column(DateTime(timezone=True), nullable=True)

    status = Column(Boolean, default=True, nullable=False)