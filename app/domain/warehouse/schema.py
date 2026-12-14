from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, ConfigDict, EmailStr, Field

from app.core.enum import WarehouseType


class WarehouseCreateRequest(BaseModel):
    """Payload for creating a warehouse (code is auto-generated)."""

    branch_id: UUID | None = None
    company_id: UUID | None = None
    name: str = Field(min_length=2, max_length=100)
    warehouse_type: WarehouseType = WarehouseType.MAIN
    address: str | None = Field(default=None, max_length=255)
    manager_id: UUID | None = None
    phone: str | None = Field(default=None, min_length=7, max_length=20, pattern=r"^\+?[1-9]\d{6,14}$")
    email: EmailStr | None = None
    description: str | None = Field(default=None, max_length=255)
    is_active: bool = True


class WarehouseUpdateRequest(BaseModel):
    """Partial update payload for a warehouse."""

    branch_id: UUID | None = None
    company_id: UUID | None = None
    name: str | None = Field(default=None, min_length=2, max_length=100)
    warehouse_type: WarehouseType | None = None
    address: str | None = Field(default=None, max_length=255)
    manager_id: UUID | None = None
    phone: str | None = Field(default=None, min_length=7, max_length=20, pattern=r"^\+?[1-9]\d{6,14}$")
    email: EmailStr | None = None
    description: str | None = Field(default=None, max_length=255)
    is_active: bool | None = None


class WarehouseResponse(BaseModel):
    """Public representation of a warehouse."""

    model_config = ConfigDict(from_attributes=True)

    id: UUID
    branch_id: UUID | None
    company_id: UUID | None
    code: str
    name: str
    warehouse_type: WarehouseType
    address: str | None
    manager_id: UUID | None
    phone: str | None
    email: EmailStr | None
    description: str | None
    create_by: UUID | None = None
    company_code: str | None = None
    is_active: bool
    created_at: datetime
    updated_at: datetime
