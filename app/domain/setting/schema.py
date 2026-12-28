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


class SystemSettingUpsertRequest(BaseModel):
    """Payload for creating or updating system & branding settings."""

    system_name: str = Field(default="KhmerOneDigital", min_length=1, max_length=150)
    support_email: str | None = Field(default="support@khmeronedigital.com", max_length=191)
    support_phone: str | None = Field(default="012 345 678", max_length=50)
    time_zone: str = Field(default="Asia/Phnom_Penh", max_length=64)
    date_format: str = Field(default="DD/MM/YYYY", max_length=32)
    time_format: str = Field(default="24h", max_length=16)
    number_format: str = Field(default="1,234.56", max_length=32)
    currency: str = Field(default="USD", max_length=16)
    week_starts_on: str = Field(default="monday", max_length=16)

    logo_url: str | None = Field(default=None, max_length=500)
    favicon_url: str | None = Field(default="/favicon.ico", max_length=500)
    sign_in_bg_url: str | None = Field(default=None, max_length=500)
    primary_color: str = Field(
        default="#2563EB",
        pattern=r"^#[0-9A-Fa-f]{6}$",
        max_length=16,
    )
    email_footer: str | None = Field(default=None, max_length=500)


class SystemSettingResponse(BaseModel):
    """Public representation of system & branding settings."""

    model_config = ConfigDict(from_attributes=True)

    id: UUID | None = None
    company_code: str | None = None
    system_name: str = "KhmerOneDigital"
    support_email: str | None = "support@khmeronedigital.com"
    support_phone: str | None = "012 345 678"
    time_zone: str = "Asia/Phnom_Penh"
    date_format: str = "DD/MM/YYYY"
    time_format: str = "24h"
    number_format: str = "1,234.56"
    currency: str = "USD"
    week_starts_on: str = "monday"
    logo_url: str | None = None
    favicon_url: str | None = "/favicon.ico"
    sign_in_bg_url: str | None = None
    primary_color: str = "#2563EB"
    email_footer: str | None = None
    created_at: datetime | None = None
    updated_at: datetime | None = None
