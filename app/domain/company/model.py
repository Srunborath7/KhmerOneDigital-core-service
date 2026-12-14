import uuid

from sqlalchemy import Boolean, Column, DateTime, JSON, String, func, text
from sqlalchemy.dialects.postgresql import UUID

from app.core.database import Base


class Company(Base):
    """Company profile record."""

    __tablename__ = "company_profile"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4, server_default=text("gen_random_uuid()"))
    code = Column(String(32), nullable=False, unique=True, index=True)
    name = Column(String(100), nullable=False, index=True)
    legal_name = Column(String(100), nullable=False, unique=True, index=True)
    business_type = Column(String(50), nullable=False)
    industry = Column(String(50), nullable=False)
    registration_no = Column(String(20), nullable=True, unique=True)
    tax_id = Column(String(20), nullable=True, unique=True)

    # Contact
    phone = Column(String(20), nullable=True, unique=True)
    email = Column(String(191), nullable=True, unique=True, index=True)
    website = Column(JSON, nullable=True)

    # Owner
    owner_name = Column(String(100), nullable=True)
    owner_phone = Column(String(20), nullable=True)
    owner_email = Column(String(191), nullable=True)

    is_active = Column(Boolean, default=True, server_default=text("true"), nullable=False)
    create_by = Column(UUID(as_uuid=True), nullable=True, index=True)
    company_code = Column(String(64), nullable=True, index=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    updated_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
        nullable=False,
    )
    deleted_at = Column(DateTime(timezone=True), nullable=True)
