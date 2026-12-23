import uuid

from sqlalchemy import (
    Boolean,
    Column,
    Date,
    DateTime,
    ForeignKey,
    Index,
    Integer,
    String,
    func,
    text,
)
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship

from app.core.database import Base


class Resign(Base):
    """Employee resignation / separation record."""

    __tablename__ = "resigns"
    __table_args__ = (
        Index("ix_resigns_company_status", "company_code", "resign_status_id"),
        Index("ix_resigns_employee_status", "employee_id", "resign_status_id"),
    )

    id = Column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4,
        server_default=text("gen_random_uuid()"),
    )
    employee_id = Column(
        UUID(as_uuid=True),
        ForeignKey("employees.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )
    resign_type_id = Column(
        UUID(as_uuid=True),
        ForeignKey("resign_types.id", ondelete="SET NULL"),
        nullable=True,
        index=True,
    )
    resign_status_id = Column(
        UUID(as_uuid=True),
        ForeignKey("resign_statuses.id", ondelete="SET NULL"),
        nullable=True,
        index=True,
    )
    resign_date = Column(Date, nullable=False)
    last_working_day = Column(Date, nullable=False)
    notice_period_days = Column(Integer, nullable=True)
    reason = Column(String(500), nullable=False)
    notes = Column(String(500), nullable=True)

    blacklist = Column(
        Boolean,
        default=False,
        server_default=text("false"),
        nullable=False,
    )
    blacklist_reason = Column(String(500), nullable=True)

    handover_completed = Column(
        Boolean,
        default=False,
        server_default=text("false"),
        nullable=False,
    )
    exit_interview_completed = Column(
        Boolean,
        default=False,
        server_default=text("false"),
        nullable=False,
    )

    reviewed_by = Column(UUID(as_uuid=True), nullable=True, index=True)
    reviewed_at = Column(DateTime(timezone=True), nullable=True)
    review_note = Column(String(500), nullable=True)

    create_by = Column(UUID(as_uuid=True), nullable=True, index=True)
    company_code = Column(String(64), nullable=True, index=True)
    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
    )
    updated_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
        nullable=False,
    )
    deleted_at = Column(DateTime(timezone=True), nullable=True)

    employee = relationship("Employee", lazy="selectin")
    resign_type = relationship("ResignType", lazy="selectin")
    resign_status = relationship("ResignStatus", lazy="selectin")
