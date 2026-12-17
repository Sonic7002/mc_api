from uuid import uuid4, UUID as PyUUID
from datetime import datetime
from sqlalchemy import String, DateTime, func, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, Relationship
from sqlalchemy.dialects.postgresql import UUID
from ..db.base import Base

class Log(Base):
    __tablename__ = "logs"

    id: Mapped[PyUUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid4)
    name: Mapped[str] = mapped_column(ForeignKey("users.name"), nullable=False)
    name_id: Mapped[PyUUID] = mapped_column(ForeignKey("users.id"), nullable=False)
    server_name: Mapped[str] = mapped_column(String, nullable=False)
    action: Mapped[str] = mapped_column(String, nullable=False)
    success: Mapped[bool] = mapped_column(nullable=False)
    error_msg: Mapped[str|None] = mapped_column(String, nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), nullable=False)

user = Relationship("User")