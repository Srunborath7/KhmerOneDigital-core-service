from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field


class PositionCreateRequest(BaseModel):
    """Payload for creating a position."""

    name: str = Field(min_length=2, max_length=100)
    description: str | None = Field(default=None, max_length=255)
    is_active: bool = True


class PositionUpdateRequest(BaseModel):
    """Partial update payload for a position."""

    name: str | None = Field(default=None, min_length=2, max_length=100)
    description: str | None = Field(default=None, max_length=255)
    is_active: bool | None = None


class PositionResponse(BaseModel):
    """Public representation of a position."""

    model_config = ConfigDict(from_attributes=True)

    id: UUID
    name: str
    description: str | None
    is_active: bool
    create_by: UUID | None = None
    company_code: str | None = None
    created_at: datetime
    updated_at: datetime
