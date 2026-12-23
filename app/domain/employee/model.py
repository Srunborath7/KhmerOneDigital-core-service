import uuid

from sqlalchemy import Boolean, Column, Date, DateTime, Enum, ForeignKey, Index, String, func, text
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship

from app.core.database import Base
from app.core.enum import EmployeeStatus, EmploymentType, Gender


class Employee(Base):
    """Core employee record."""

    __tablename__ = "employees"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4, server_default=text("gen_random_uuid()"))
    auth_account_id = Column(UUID(as_uuid=True), nullable=True, unique=True, index=True)

    employee_code = Column(String(32), nullable=False, unique=True, index=True)
    first_name = Column(String(100), nullable=False)
    last_name = Column(String(100), nullable=False)
    email = Column(String(191), nullable=False, unique=True, index=True)
    phone_number = Column(String(20), nullable=True, unique=True, index=True)

    gender = Column(Enum(Gender, name="employee_gender", native_enum=False, length=16), nullable=True)
    date_of_birth = Column(Date, nullable=True)
    hire_date = Column(Date, nullable=False)

    department_id = Column(UUID(as_uuid=True), ForeignKey("departments.id", ondelete="SET NULL"), nullable=True, index=True)
    position_id = Column(UUID(as_uuid=True), ForeignKey("positions.id", ondelete="SET NULL"), nullable=True, index=True)
    employee_type_id = Column(UUID(as_uuid=True), ForeignKey("employee_types.id", ondelete="SET NULL"), nullable=True, index=True)
    position = Column(String(100), nullable=True)
    employment_type = Column(
        Enum(EmploymentType, name="employment_type", native_enum=False, length=32),
        default=EmploymentType.FULL_TIME,
        server_default=text("'full_time'"),
        nullable=False,
    )
    status = Column(
        Enum(EmployeeStatus, name="employee_status", native_enum=False, length=32),
        default=EmployeeStatus.ACTIVE,
        server_default=text("'active'"),
        nullable=False,
    )
    address = Column(String(255), nullable=True)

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

    department_obj = relationship("Department", back_populates="employees", lazy="selectin")
    position_obj = relationship("Position", back_populates="employees", lazy="selectin")
    employee_type = relationship("EmployeeType", lazy="selectin")

    __table_args__ = (Index("ix_employees_status_active", "status", "is_active"),)
