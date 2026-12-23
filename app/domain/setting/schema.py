from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field


class ResignTypeSummary(BaseModel):
    """Minimal resignation type details nested in resignation responses."""

    model_config = ConfigDict(from_attributes=True)

    id: UUID
    name: str


class ResignTypeCreateRequest(BaseModel):
    """Payload for creating a resignation type."""

    name: str = Field(min_length=2, max_length=100)
    description: str | None = Field(default=None, max_length=255)
    is_active: bool = True


class ResignTypeUpdateRequest(BaseModel):
    """Partial update payload for a resignation type."""

    name: str | None = Field(default=None, min_length=2, max_length=100)
    description: str | None = Field(default=None, max_length=255)
    is_active: bool | None = None


class ResignTypeResponse(BaseModel):
    """Public representation of a resignation type."""

    model_config = ConfigDict(from_attributes=True)

    id: UUID
    name: str
    description: str | None = None
    is_active: bool
    create_by: UUID | None = None
    company_code: str | None = None
    created_at: datetime
    updated_at: datetime


class ResignStatusSummary(BaseModel):
    """Minimal resignation status details nested in resignation responses."""

    model_config = ConfigDict(from_attributes=True)

    id: UUID
    name: str
    color: str | None = None


class ResignStatusCreateRequest(BaseModel):
    """Payload for creating a resignation status."""

    name: str = Field(min_length=2, max_length=100)
    description: str | None = Field(default=None, max_length=255)
    color: str | None = Field(default=None, max_length=32)
    is_default: bool = False
    is_active: bool = True


class ResignStatusUpdateRequest(BaseModel):
    """Partial update payload for a resignation status."""

    name: str | None = Field(default=None, min_length=2, max_length=100)
    description: str | None = Field(default=None, max_length=255)
    color: str | None = Field(default=None, max_length=32)
    is_default: bool | None = None
    is_active: bool | None = None


class ResignStatusResponse(BaseModel):
    """Public representation of a resignation status."""

    model_config = ConfigDict(from_attributes=True)

    id: UUID
    name: str
    description: str | None = None
    color: str | None = None
    is_default: bool
    is_active: bool
    create_by: UUID | None = None
    company_code: str | None = None
    created_at: datetime
    updated_at: datetime


class EmployeeTypeSummary(BaseModel):
    """Minimal employee type details nested in employee responses."""

    model_config = ConfigDict(from_attributes=True)

    id: UUID
    name: str


class EmployeeTypeCreateRequest(BaseModel):
    """Payload for creating an employee type."""

    name: str = Field(min_length=2, max_length=100)
    description: str | None = Field(default=None, max_length=255)
    is_active: bool = True


class EmployeeTypeUpdateRequest(BaseModel):
    """Partial update payload for an employee type."""

    name: str | None = Field(default=None, min_length=2, max_length=100)
    description: str | None = Field(default=None, max_length=255)
    is_active: bool | None = None


class EmployeeTypeResponse(BaseModel):
    """Public representation of an employee type."""

    model_config = ConfigDict(from_attributes=True)

    id: UUID
    name: str
    description: str | None = None
    is_active: bool
    create_by: UUID | None = None
    company_code: str | None = None
    created_at: datetime
    updated_at: datetime
