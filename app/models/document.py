
from datetime import datetime, timezone

from sqlalchemy import Column, DateTime, Integer, String

from app.db.database import Base


class Document(Base):
    __tablename__ = "documents"

    id = Column(Integer, primary_key=True, index=True)

    filename = Column(String(255), nullable=False)

    file_type = Column(String(20), nullable=False)

    chunk_count = Column(Integer, default=0)

    upload_time = Column(
        DateTime,
        default=lambda: datetime.now(timezone.utc),
    )
