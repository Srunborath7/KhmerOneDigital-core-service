from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, ConfigDict, EmailStr, Field


class SupplierTypeSummary(BaseModel):
    """Minimal supplier type details nested in supplier responses."""

    model_config = ConfigDict(from_attributes=True)

    id: UUID
    name: str


class SupplierTypeCreateRequest(BaseModel):
    """Payload for creating a supplier type."""

    name: str = Field(min_length=2, max_length=100)
    description: str | None = Field(default=None, max_length=255)
    is_active: bool = True


class SupplierTypeUpdateRequest(BaseModel):
    """Partial update payload for a supplier type."""

    name: str | None = Field(default=None, min_length=2, max_length=100)
    description: str | None = Field(default=None, max_length=255)
    is_active: bool | None = None


class SupplierTypeResponse(BaseModel):
    """Public representation of a supplier type."""

    model_config = ConfigDict(from_attributes=True)

    id: UUID
    name: str
    description: str | None = None
    is_active: bool
    create_by: UUID | None = None
    company_code: str | None = None
    created_at: datetime
    updated_at: datetime


class SupplierCreateRequest(BaseModel):
    """Payload for creating a supplier."""

    code: str | None = Field(default=None, max_length=64)
    name: str = Field(min_length=2, max_length=150)
    supplier_type_id: UUID | None = None
    contact_name: str | None = Field(default=None, max_length=150)
    phone: str | None = Field(default=None, max_length=50)
    email: EmailStr | None = None
    address: str | None = Field(default=None, max_length=255)
    tax_id: str | None = Field(default=None, max_length=64)
    notes: str | None = Field(default=None, max_length=500)
    is_active: bool = True


class SupplierUpdateRequest(BaseModel):
    """Partial update payload for a supplier."""

    code: str | None = Field(default=None, max_length=64)
    name: str | None = Field(default=None, min_length=2, max_length=150)
    supplier_type_id: UUID | None = None
    contact_name: str | None = Field(default=None, max_length=150)
    phone: str | None = Field(default=None, max_length=50)
    email: EmailStr | None = None
    address: str | None = Field(default=None, max_length=255)
    tax_id: str | None = Field(default=None, max_length=64)
    notes: str | None = Field(default=None, max_length=500)
    is_active: bool | None = None


class SupplierResponse(BaseModel):
    """Public representation of a supplier."""

    model_config = ConfigDict(from_attributes=True)

    id: UUID
    code: str | None = None
    name: str
    supplier_type_id: UUID | None = None
    supplier_type: SupplierTypeSummary | None = None
    contact_name: str | None = None
    phone: str | None = None
    email: str | None = None
    address: str | None = None
    tax_id: str | None = None
    notes: str | None = None
    is_active: bool
    create_by: UUID | None = None
    company_code: str | None = None
    created_at: datetime
    updated_at: datetime
