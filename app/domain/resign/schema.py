from datetime import date, datetime
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field, model_validator

from app.domain.setting.schema import ResignStatusSummary, ResignTypeSummary


class ResignEmployeeSummary(BaseModel):
    """Minimal employee details nested in resignation responses."""

    model_config = ConfigDict(from_attributes=True)

    id: UUID
    employee_code: str
    first_name: str
    last_name: str
    email: str
    position: str | None = None


class ResignCreateRequest(BaseModel):
    """Payload for submitting a resignation record."""

    employee_id: UUID
    resign_type_id: UUID | None = None
    resign_status_id: UUID | None = None
    resign_date: date
    last_working_day: date
    notice_period_days: int | None = Field(default=None, ge=0, le=365)
    reason: str = Field(min_length=2, max_length=500)
    notes: str | None = Field(default=None, max_length=500)
    blacklist: bool = False
    blacklist_reason: str | None = Field(default=None, max_length=500)
    handover_completed: bool = False
    exit_interview_completed: bool = False

    @model_validator(mode="after")
    def validate_dates(self) -> "ResignCreateRequest":
        if self.last_working_day < self.resign_date:
            raise ValueError("last_working_day cannot be earlier than resign_date.")
        if not self.blacklist:
            self.blacklist_reason = None
        return self


class ResignUpdateRequest(BaseModel):
    """Partial update payload for a resignation record."""

    resign_type_id: UUID | None = None
    resign_status_id: UUID | None = None
    resign_date: date | None = None
    last_working_day: date | None = None
    notice_period_days: int | None = Field(default=None, ge=0, le=365)
    reason: str | None = Field(default=None, min_length=2, max_length=500)
    notes: str | None = Field(default=None, max_length=500)
    blacklist: bool | None = None
    blacklist_reason: str | None = Field(default=None, max_length=500)
    handover_completed: bool | None = None
    exit_interview_completed: bool | None = None

    @model_validator(mode="after")
    def validate_dates(self) -> "ResignUpdateRequest":
        if (
            self.resign_date is not None
            and self.last_working_day is not None
            and self.last_working_day < self.resign_date
        ):
            raise ValueError("last_working_day cannot be earlier than resign_date.")
        if self.blacklist is False:
            self.blacklist_reason = None
        return self


class ResignReviewRequest(BaseModel):
    """Payload for updating a resignation's status during review."""

    resign_status_id: UUID
    review_note: str | None = Field(default=None, max_length=500)
    blacklist: bool | None = None
    blacklist_reason: str | None = Field(default=None, max_length=500)


class ResignResponse(BaseModel):
    """Public representation of a resignation record."""

    model_config = ConfigDict(from_attributes=True)

    id: UUID
    employee_id: UUID
    employee: ResignEmployeeSummary | None = None
    resign_type_id: UUID | None = None
    resign_type: ResignTypeSummary | None = None
    resign_status_id: UUID | None = None
    resign_status: ResignStatusSummary | None = None
    resign_date: date
    last_working_day: date
    notice_period_days: int | None = None
    reason: str
    notes: str | None = None
    blacklist: bool
    blacklist_reason: str | None = None
    handover_completed: bool
    exit_interview_completed: bool
    reviewed_by: UUID | None = None
    reviewed_at: datetime | None = None
    review_note: str | None = None
    create_by: UUID | None = None
    company_code: str | None = None
    created_at: datetime
    updated_at: datetime
