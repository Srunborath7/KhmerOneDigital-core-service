from datetime import date, datetime
from uuid import UUID

from pydantic import BaseModel, ConfigDict, EmailStr, Field

from app.core.enum import EmployeeStatus, EmploymentType, Gender


class EmployeeCreateRequest(BaseModel):
    """Payload for creating an employee record (employee_code is auto-generated)."""

    auth_account_id: UUID | None = None
    first_name: str = Field(min_length=1, max_length=100)
    last_name: str = Field(min_length=1, max_length=100)
    email: EmailStr
    phone_number: str | None = Field(default=None, min_length=7, max_length=20, pattern=r"^\+?[1-9]\d{6,14}$")
    gender: Gender | None = None
    date_of_birth: date | None = None
    hire_date: date
    department_id: UUID | None = None
    position_id: UUID | None = None
    employee_type_id: UUID | None = None
    employment_type: EmploymentType = EmploymentType.FULL_TIME
    status: EmployeeStatus = EmployeeStatus.ACTIVE
    address: str | None = Field(default=None, max_length=255)


class EmployeeUpdateRequest(BaseModel):
    """Partial update payload for an employee record."""

    auth_account_id: UUID | None = None
    first_name: str | None = Field(default=None, min_length=1, max_length=100)
    last_name: str | None = Field(default=None, min_length=1, max_length=100)
    email: EmailStr | None = None
    phone_number: str | None = Field(default=None, min_length=7, max_length=20, pattern=r"^\+?[1-9]\d{6,14}$")
    gender: Gender | None = None
    date_of_birth: date | None = None
    hire_date: date | None = None
    department_id: UUID | None = None
    position_id: UUID | None = None
    employee_type_id: UUID | None = None
    employment_type: EmploymentType | None = None
    status: EmployeeStatus | None = None
    address: str | None = Field(default=None, max_length=255)
    is_active: bool | None = None


class EmployeeResponse(BaseModel):
    """Public representation of an employee."""

    model_config = ConfigDict(from_attributes=True)

    id: UUID
    auth_account_id: UUID | None
    employee_code: str
    first_name: str
    last_name: str
    email: EmailStr
    phone_number: str | None
    gender: Gender | None
    date_of_birth: date | None
    hire_date: date
    department_id: UUID | None
    position_id: UUID | None = None
    employee_type_id: UUID | None = None
    position: str | None
    employment_type: EmploymentType
    status: EmployeeStatus
    address: str | None
    create_by: UUID | None = None
    company_code: str | None = None
    is_active: bool
    created_at: datetime
    updated_at: datetime


class EmployeeTypeCreateRequest(BaseModel):
    """Payload for creating an employee type."""

    name: str = Field(min_length=2, max_length=50)
    description: str | None = Field(default=None, max_length=255)
    is_active: bool = True


class EmployeeTypeUpdateRequest(BaseModel):
    """Partial update payload for an employee type."""

    name: str | None = Field(default=None, min_length=2, max_length=50)
    description: str | None = Field(default=None, max_length=255)
    is_active: bool | None = None


class EmployeeTypeResponse(BaseModel):
    """Public representation of an employee type."""

    model_config = ConfigDict(from_attributes=True)

    id: UUID
    name: str
    description: str | None
    is_active: bool
    create_by: UUID | None = None
    company_code: str | None = None
    created_at: datetime
    updated_at: datetime
