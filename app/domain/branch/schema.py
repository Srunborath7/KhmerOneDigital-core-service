from datetime import datetime
from typing import Any
from uuid import UUID

from pydantic import BaseModel, ConfigDict, EmailStr, Field


class BranchCreateRequest(BaseModel):
    """Payload for creating a branch (code is auto-generated)."""

    company_id: UUID | None = None
    name: str = Field(min_length=2, max_length=50)
    address: str | None = Field(default=None, max_length=250)

    phone: str | None = Field(default=None, min_length=7, max_length=20, pattern=r"^\+?[1-9]\d{6,14}$")
    email: EmailStr | None = None
    website: dict[str, Any] | list[str] | str | None = None

    owner_name: str | None = Field(default=None, min_length=1, max_length=100)
    owner_phone: str | None = Field(default=None, min_length=7, max_length=20, pattern=r"^\+?[1-9]\d{6,14}$")
    owner_email: EmailStr | None = None

    is_active: bool = True


class BranchUpdateRequest(BaseModel):
    """Partial update payload for a branch."""

    company_id: UUID | None = None
    name: str | None = Field(default=None, min_length=2, max_length=50)
    address: str | None = Field(default=None, max_length=250)

    phone: str | None = Field(default=None, min_length=7, max_length=20, pattern=r"^\+?[1-9]\d{6,14}$")
    email: EmailStr | None = None
    website: dict[str, Any] | list[str] | str | None = None

    owner_name: str | None = Field(default=None, min_length=1, max_length=100)
    owner_phone: str | None = Field(default=None, min_length=7, max_length=20, pattern=r"^\+?[1-9]\d{6,14}$")
    owner_email: EmailStr | None = None

    is_active: bool | None = None


class BranchResponse(BaseModel):
    """Public representation of a branch."""

    model_config = ConfigDict(from_attributes=True)

    id: UUID
    company_id: UUID | None
    code: str
    name: str
    address: str | None
    phone: str | None
    email: EmailStr | None
    website: dict[str, Any] | list[str] | str | None
    owner_name: str | None
    owner_phone: str | None
    owner_email: EmailStr | None
    create_by: UUID | None = None
    company_code: str | None = None
    is_active: bool
    created_at: datetime
    updated_at: datetime
