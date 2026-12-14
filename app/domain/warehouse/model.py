import uuid

from sqlalchemy import Boolean, Column, DateTime, Enum, ForeignKey, String, func, text
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship

from app.core.database import Base
from app.core.enum import WarehouseType


class Warehouse(Base):
    """Warehouse record."""

    __tablename__ = "warehouses"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4, server_default=text("gen_random_uuid()"))
    branch_id = Column(
        UUID(as_uuid=True),
        ForeignKey("branch.id", ondelete="SET NULL"),
        nullable=True,
        index=True,
    )
    company_id = Column(
        UUID(as_uuid=True),
        ForeignKey("company_profile.id", ondelete="SET NULL"),
        nullable=True,
        index=True,
    )
    code = Column(String(32), nullable=False, unique=True, index=True)
    name = Column(String(100), nullable=False, unique=True, index=True)
    warehouse_type = Column(
        Enum(WarehouseType, name="warehouse_type", native_enum=False, length=32),
        default=WarehouseType.MAIN,
        server_default=text("'main'"),
        nullable=False,
    )
    address = Column(String(255), nullable=True)
    manager_id = Column(UUID(as_uuid=True), nullable=True, index=True)
    phone = Column(String(20), nullable=True)
    email = Column(String(191), nullable=True)
    description = Column(String(255), nullable=True)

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

    branch = relationship("Branch", lazy="selectin")
    company = relationship("Company", lazy="selectin")