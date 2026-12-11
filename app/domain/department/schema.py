from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field


class DepartmentCreateRequest(BaseModel):
    """Payload for creating a department (code is auto-generated)."""

    name: str = Field(min_length=2, max_length=100)
    description: str | None = Field(default=None, max_length=255)
    manager_id: UUID | None = None
    is_active: bool = True


class DepartmentUpdateRequest(BaseModel):
    """Partial update payload for a department."""

    name: str | None = Field(default=None, min_length=2, max_length=100)
    description: str | None = Field(default=None, max_length=255)
    manager_id: UUID | None = None
    is_active: bool | None = None


class DepartmentResponse(BaseModel):
    """Public representation of a department."""

    model_config = ConfigDict(from_attributes=True)

    id: UUID
    code: str
    name: str
    description: str | None
    manager_id: UUID | None
    create_by: UUID | None = None
    company_code: str | None = None
    is_active: bool
    created_at: datetime
    updated_at: datetime
