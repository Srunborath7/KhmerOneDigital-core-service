import uuid

from sqlalchemy import (
    Boolean,
    Column,
    DateTime,
    String,
    UniqueConstraint,
    func,
    text,
)
from sqlalchemy.dialects.postgresql import UUID

from app.core.database import Base


class ResignType(Base):
    """Configurable resignation / separation type definition."""

    __tablename__ = "resign_types"
    __table_args__ = (
        UniqueConstraint(
            "company_code", "name", name="uq_resign_types_company_name"
        ),
    )

    id = Column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4,
        server_default=text("gen_random_uuid()"),
    )
    name = Column(String(100), nullable=False, index=True)
    description = Column(String(255), nullable=True)
    is_active = Column(
        Boolean,
        default=True,
        server_default=text("true"),
        nullable=False,
    )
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


class ResignStatus(Base):
    """Configurable resignation workflow status definition."""

    __tablename__ = "resign_statuses"
    __table_args__ = (
        UniqueConstraint(
            "company_code", "name", name="uq_resign_statuses_company_name"
        ),
    )

    id = Column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4,
        server_default=text("gen_random_uuid()"),
    )
    name = Column(String(100), nullable=False, index=True)
    description = Column(String(255), nullable=True)
    color = Column(String(32), nullable=True)
    is_default = Column(
        Boolean,
        default=False,
        server_default=text("false"),
        nullable=False,
    )
    is_active = Column(
        Boolean,
        default=True,
        server_default=text("true"),
        nullable=False,
    )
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


class EmployeeType(Base):
    """Configurable employee / employment type definition."""

    __tablename__ = "employee_types"
    __table_args__ = (
        UniqueConstraint(
            "company_code", "name", name="uq_employee_types_company_name"
        ),
    )

    id = Column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4,
        server_default=text("gen_random_uuid()"),
    )
    name = Column(String(100), nullable=False, index=True)
    description = Column(String(255), nullable=True)
    is_active = Column(
        Boolean,
        default=True,
        server_default=text("true"),
        nullable=False,
    )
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
