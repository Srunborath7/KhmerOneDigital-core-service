from datetime import datetime, timezone
from uuid import UUID

from app.core.exception import BadRequestException, NotFoundException
from app.domain.resign.model import Resign
from app.domain.resign.schema import (
    ResignCreateRequest,
    ResignReviewRequest,
    ResignUpdateRequest,
)
from app.repositories.employee_repository import EmployeeRepository
from app.repositories.resign_repository import ResignRepository
from app.repositories.setting_repository import (
    ResignStatusRepository,
    ResignTypeRepository,
)
from app.services.base.base_service import BaseService


class ResignService(BaseService[Resign, ResignRepository]):
    """Business logic for Resign management."""

    def __init__(
        self,
        repo: ResignRepository,
        employee_repo: EmployeeRepository | None = None,
        resign_type_repo: ResignTypeRepository | None = None,
        resign_status_repo: ResignStatusRepository | None = None,
    ) -> None:
        super().__init__(repo, entity_name="Resign")
        self.employee_repo = employee_repo
        self.resign_type_repo = resign_type_repo
        self.resign_status_repo = resign_status_repo

    async def _validate_refs(
        self,
        *,
        employee_id: UUID | None = None,
        resign_type_id: UUID | None = None,
        resign_status_id: UUID | None = None,
    ) -> None:
        if employee_id is not None and self.employee_repo is not None:
            if await self.employee_repo.get_active_by_id(employee_id) is None:
                raise BadRequestException("Employee not found.")
        if resign_type_id is not None and self.resign_type_repo is not None:
            if await self.resign_type_repo.get_active_by_id(resign_type_id) is None:
                raise BadRequestException("Resign type not found.")
        if resign_status_id is not None and self.resign_status_repo is not None:
            if await self.resign_status_repo.get_active_by_id(resign_status_id) is None:
                raise BadRequestException("Resign status not found.")

    async def get_resign(self, resign_id: UUID) -> Resign:
        item = await self.repo.get_active_by_id(resign_id)
        if item is None:
            raise NotFoundException("Resign record not found.")
        return item

    async def list_resigns(
        self,
        skip: int = 0,
        limit: int = 100,
        employee_id: UUID | None = None,
        resign_type_id: UUID | None = None,
        resign_status_id: UUID | None = None,
        blacklist: bool | None = None,
        search: str | None = None,
        company_code: str | None = None,
    ) -> list[Resign]:
        return await self.repo.list_active(
            skip=skip,
            limit=limit,
            employee_id=employee_id,
            resign_type_id=resign_type_id,
            resign_status_id=resign_status_id,
            blacklist=blacklist,
            search=search,
            company_code=company_code,
        )

    async def create_resign(
        self,
        payload: ResignCreateRequest,
        create_by: UUID,
        company_code: str | None = None,
    ) -> Resign:
        await self._validate_refs(
            employee_id=payload.employee_id,
            resign_type_id=payload.resign_type_id,
            resign_status_id=payload.resign_status_id,
        )
        data = payload.model_dump()
        data["reason"] = payload.reason.strip()
        if data.get("notice_period_days") is None:
            data["notice_period_days"] = (
                payload.last_working_day - payload.resign_date
            ).days
        data["create_by"] = create_by
        data["company_code"] = company_code
        return await self.repo.create(Resign(**data))

    async def update_resign(
        self,
        resign_id: UUID,
        payload: ResignUpdateRequest,
    ) -> Resign:
        item = await self.get_resign(resign_id)
        data = payload.model_dump(exclude_unset=True)

        await self._validate_refs(
            resign_type_id=data.get("resign_type_id"),
            resign_status_id=data.get("resign_status_id"),
        )

        next_resign_date = data.get("resign_date", item.resign_date)
        next_last_day = data.get("last_working_day", item.last_working_day)
        if next_last_day < next_resign_date:
            raise BadRequestException(
                "last_working_day cannot be earlier than resign_date."
            )

        if "reason" in data and data["reason"] is not None:
            data["reason"] = data["reason"].strip()

        return await self.repo.update(item, data)

    async def review_resign(
        self,
        resign_id: UUID,
        payload: ResignReviewRequest,
        reviewed_by: UUID,
    ) -> Resign:
        item = await self.get_resign(resign_id)
        await self._validate_refs(resign_status_id=payload.resign_status_id)

        data: dict = {
            "resign_status_id": payload.resign_status_id,
            "review_note": payload.review_note,
            "reviewed_by": reviewed_by,
            "reviewed_at": datetime.now(timezone.utc),
        }
        if payload.blacklist is not None:
            data["blacklist"] = payload.blacklist
            data["blacklist_reason"] = (
                payload.blacklist_reason if payload.blacklist else None
            )

        return await self.repo.update(item, data)

    async def delete_resign(self, resign_id: UUID) -> None:
        item = await self.get_resign(resign_id)
        await self.repo.soft_delete(item)
