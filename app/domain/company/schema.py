from datetime import datetime
from typing import Any
from uuid import UUID

from pydantic import BaseModel, ConfigDict, EmailStr, Field


class CompanyCreateRequest(BaseModel):
    """Payload for creating a company profile."""

    code: str = Field(min_length=2, max_length=32)
    name: str = Field(min_length=2, max_length=100)
    legal_name: str = Field(min_length=2, max_length=100)
    business_type: str = Field(min_length=2, max_length=20)
    industry: str = Field(min_length=2, max_length=50)
    registration_no: str | None = Field(default=None, max_length=20)
    tax_id: str | None = Field(default=None, max_length=20)

    phone: str | None = Field(default=None, min_length=7, max_length=20, pattern=r"^\+?[1-9]\d{6,14}$")
    email: EmailStr | None = None
    website: dict[str, Any] | list[str] | str | None = None

    owner_name: str | None = Field(default=None, min_length=1, max_length=100)
    owner_phone: str | None = Field(default=None, min_length=7, max_length=20, pattern=r"^\+?[1-9]\d{6,14}$")
    owner_email: EmailStr | None = None

    is_active: bool = True


class CompanyUpdateRequest(BaseModel):
    """Partial update payload for a company profile."""

    code: str | None = Field(default=None, min_length=2, max_length=32)
    name: str | None = Field(default=None, min_length=2, max_length=100)
    legal_name: str | None = Field(default=None, min_length=2, max_length=100)
    business_type: str | None = Field(default=None, min_length=2, max_length=20)
    industry: str | None = Field(default=None, min_length=2, max_length=50)
    registration_no: str | None = Field(default=None, max_length=20)
    tax_id: str | None = Field(default=None, max_length=20)

    phone: str | None = Field(default=None, min_length=7, max_length=20, pattern=r"^\+?[1-9]\d{6,14}$")
    email: EmailStr | None = None
    website: dict[str, Any] | list[str] | str | None = None

    owner_name: str | None = Field(default=None, min_length=1, max_length=100)
    owner_phone: str | None = Field(default=None, min_length=7, max_length=20, pattern=r"^\+?[1-9]\d{6,14}$")
    owner_email: EmailStr | None = None

    is_active: bool | None = None


class CompanyResponse(BaseModel):
    """Public representation of a company profile."""

    model_config = ConfigDict(from_attributes=True)

    id: UUID
    code: str
    name: str
    legal_name: str
    business_type: str
    industry: str
    registration_no: str | None
    tax_id: str | None
    phone: str | None
    email: EmailStr | None
    website: dict[str, Any] | list[str] | str | None
    owner_name: str | None
    owner_phone: str | None
    owner_email: EmailStr | None
    create_by: UUID | None = None
    is_active: bool
    created_at: datetime
    updated_at: datetime
