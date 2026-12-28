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


class SystemSetting(Base):
    """Per-tenant general and branding settings."""

    __tablename__ = "system_settings"

    id = Column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4,
        server_default=text("gen_random_uuid()"),
    )
    company_code = Column(String(64), nullable=True, unique=True, index=True)

    system_name = Column(
        String(150),
        default="KhmerOneDigital",
        server_default=text("'KhmerOneDigital'"),
        nullable=False,
    )
    support_email = Column(String(191), nullable=True)
    support_phone = Column(String(50), nullable=True)
    time_zone = Column(
        String(64),
        default="Asia/Phnom_Penh",
        server_default=text("'Asia/Phnom_Penh'"),
        nullable=False,
    )
    date_format = Column(
        String(32),
        default="DD/MM/YYYY",
        server_default=text("'DD/MM/YYYY'"),
        nullable=False,
    )
    time_format = Column(
        String(16),
        default="24h",
        server_default=text("'24h'"),
        nullable=False,
    )
    number_format = Column(
        String(32),
        default="1,234.56",
        server_default=text("'1,234.56'"),
        nullable=False,
    )
    currency = Column(
        String(16),
        default="USD",
        server_default=text("'USD'"),
        nullable=False,
    )
    week_starts_on = Column(
        String(16),
        default="monday",
        server_default=text("'monday'"),
        nullable=False,
    )

    logo_url = Column(String(500), nullable=True)
    favicon_url = Column(String(500), nullable=True)
    sign_in_bg_url = Column(String(500), nullable=True)
    primary_color = Column(
        String(16),
        default="#2563EB",
        server_default=text("'#2563EB'"),
        nullable=False,
    )
    email_footer = Column(String(500), nullable=True)

    create_by = Column(UUID(as_uuid=True), nullable=True, index=True)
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
