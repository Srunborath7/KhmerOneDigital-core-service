import uuid

from sqlalchemy import Boolean, Column, DateTime, ForeignKey, JSON, String, func, text
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship

from app.core.database import Base


class Branch(Base):
    """Branch record."""

    __tablename__ = "branch"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4, server_default=text("gen_random_uuid()"))
    company_id = Column(
        UUID(as_uuid=True),
        ForeignKey("company_profile.id", ondelete="SET NULL"),
        nullable=True,
        index=True,
    )
    name = Column(String(50), nullable=False, unique=True, index=True)
    code = Column(String(32), nullable=False, unique=True, index=True)
    address = Column(String(250), nullable=True)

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

    company = relationship("Company", lazy="selectin")
