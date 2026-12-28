from uuid import UUID

from app.core.exception import ConflictException, NotFoundException
from app.domain.setting.model import (
    EmployeeType,
    ResignStatus,
    ResignType,
    SystemSetting,
)
from app.domain.setting.schema import (
    EmployeeTypeCreateRequest,
    EmployeeTypeUpdateRequest,
    ResignStatusCreateRequest,
    ResignStatusUpdateRequest,
    ResignTypeCreateRequest,
    ResignTypeUpdateRequest,
    SystemSettingResponse,
    SystemSettingUpsertRequest,
)
from app.repositories.setting_repository import (
    EmployeeTypeRepository,
    ResignStatusRepository,
    ResignTypeRepository,
    SystemSettingRepository,
)
from app.services.base.base_service import BaseService


class ResignTypeService(BaseService[ResignType, ResignTypeRepository]):
    """Business logic for ResignType management."""

    def __init__(self, repo: ResignTypeRepository) -> None:
        super().__init__(repo, entity_name="ResignType")

    async def get_resign_type(self, type_id: UUID) -> ResignType:
        item = await self.repo.get_active_by_id(type_id)
        if item is None:
            raise NotFoundException("Resign type not found.")
        return item

    async def list_resign_types(
        self,
        skip: int = 0,
        limit: int = 100,
        is_active: bool | None = None,
        company_code: str | None = None,
    ) -> list[ResignType]:
        return await self.repo.list_active(
            skip=skip,
            limit=limit,
            is_active=is_active,
            company_code=company_code,
        )

    async def create_resign_type(
        self,
        payload: ResignTypeCreateRequest,
        create_by: UUID,
        company_code: str | None = None,
    ) -> ResignType:
        trimmed_name = payload.name.strip()
        if await self.repo.get_by_name(trimmed_name, company_code=company_code) is not None:
            raise ConflictException("Resign type name already exists.")
        data = payload.model_dump()
        data["name"] = trimmed_name
        data["create_by"] = create_by
        data["company_code"] = company_code
        return await self.repo.create(ResignType(**data))

    async def update_resign_type(
        self,
        type_id: UUID,
        payload: ResignTypeUpdateRequest,
    ) -> ResignType:
        item = await self.get_resign_type(type_id)
        data = payload.model_dump(exclude_unset=True)
        if "name" in data and data["name"] is not None:
            trimmed_name = data["name"].strip()
            data["name"] = trimmed_name
            if trimmed_name != item.name:
                if (
                    await self.repo.get_by_name(
                        trimmed_name, company_code=item.company_code
                    )
                    is not None
                ):
                    raise ConflictException("Resign type name already exists.")
        return await self.repo.update(item, data)

    async def delete_resign_type(self, type_id: UUID) -> None:
        item = await self.get_resign_type(type_id)
        await self.repo.soft_delete(item)


class ResignStatusService(BaseService[ResignStatus, ResignStatusRepository]):
    """Business logic for ResignStatus management."""

    def __init__(self, repo: ResignStatusRepository) -> None:
        super().__init__(repo, entity_name="ResignStatus")

    async def get_resign_status(self, status_id: UUID) -> ResignStatus:
        item = await self.repo.get_active_by_id(status_id)
        if item is None:
            raise NotFoundException("Resign status not found.")
        return item

    async def list_resign_statuses(
        self,
        skip: int = 0,
        limit: int = 100,
        is_active: bool | None = None,
        company_code: str | None = None,
    ) -> list[ResignStatus]:
        return await self.repo.list_active(
            skip=skip,
            limit=limit,
            is_active=is_active,
            company_code=company_code,
        )

    async def create_resign_status(
        self,
        payload: ResignStatusCreateRequest,
        create_by: UUID,
        company_code: str | None = None,
    ) -> ResignStatus:
        trimmed_name = payload.name.strip()
        if await self.repo.get_by_name(trimmed_name, company_code=company_code) is not None:
            raise ConflictException("Resign status name already exists.")
        data = payload.model_dump()
        data["name"] = trimmed_name
        data["create_by"] = create_by
        data["company_code"] = company_code
        return await self.repo.create(ResignStatus(**data))

    async def update_resign_status(
        self,
        status_id: UUID,
        payload: ResignStatusUpdateRequest,
    ) -> ResignStatus:
        item = await self.get_resign_status(status_id)
        data = payload.model_dump(exclude_unset=True)
        if "name" in data and data["name"] is not None:
            trimmed_name = data["name"].strip()
            data["name"] = trimmed_name
            if trimmed_name != item.name:
                if (
                    await self.repo.get_by_name(
                        trimmed_name, company_code=item.company_code
                    )
                    is not None
                ):
                    raise ConflictException("Resign status name already exists.")
        return await self.repo.update(item, data)

    async def delete_resign_status(self, status_id: UUID) -> None:
        item = await self.get_resign_status(status_id)
        await self.repo.soft_delete(item)


class EmployeeTypeService(BaseService[EmployeeType, EmployeeTypeRepository]):
    """Business logic for EmployeeType management."""

    def __init__(self, repo: EmployeeTypeRepository) -> None:
        super().__init__(repo, entity_name="EmployeeType")

    async def get_employee_type(self, type_id: UUID) -> EmployeeType:
        item = await self.repo.get_active_by_id(type_id)
        if item is None:
            raise NotFoundException("Employee type not found.")
        return item

    async def list_employee_types(
        self,
        skip: int = 0,
        limit: int = 100,
        is_active: bool | None = None,
        company_code: str | None = None,
    ) -> list[EmployeeType]:
        return await self.repo.list_active(
            skip=skip,
            limit=limit,
            is_active=is_active,
            company_code=company_code,
        )

    async def create_employee_type(
        self,
        payload: EmployeeTypeCreateRequest,
        create_by: UUID,
        company_code: str | None = None,
    ) -> EmployeeType:
        trimmed_name = payload.name.strip()
        if await self.repo.get_by_name(trimmed_name, company_code=company_code) is not None:
            raise ConflictException("Employee type name already exists.")
        data = payload.model_dump()
        data["name"] = trimmed_name
        data["create_by"] = create_by
        data["company_code"] = company_code
        return await self.repo.create(EmployeeType(**data))

    async def update_employee_type(
        self,
        type_id: UUID,
        payload: EmployeeTypeUpdateRequest,
    ) -> EmployeeType:
        item = await self.get_employee_type(type_id)
        data = payload.model_dump(exclude_unset=True)
        if "name" in data and data["name"] is not None:
            trimmed_name = data["name"].strip()
            data["name"] = trimmed_name
            if trimmed_name != item.name:
                if (
                    await self.repo.get_by_name(
                        trimmed_name, company_code=item.company_code
                    )
                    is not None
                ):
                    raise ConflictException("Employee type name already exists.")
        return await self.repo.update(item, data)

    async def delete_employee_type(self, type_id: UUID) -> None:
        item = await self.get_employee_type(type_id)
        await self.repo.soft_delete(item)


class SystemSettingService(BaseService[SystemSetting, SystemSettingRepository]):
    """Business logic for per-tenant general and branding settings."""

    def __init__(self, repo: SystemSettingRepository) -> None:
        super().__init__(repo, entity_name="SystemSetting")

    async def get_system_setting(
        self, company_code: str | None = None
    ) -> SystemSetting | SystemSettingResponse:
        existing = await self.repo.get_by_company_code(company_code)
        if existing is not None:
            return existing
        return SystemSettingResponse(company_code=company_code)

    async def upsert_system_setting(
        self,
        payload: SystemSettingUpsertRequest,
        create_by: UUID,
        company_code: str | None = None,
    ) -> SystemSetting:
        data = payload.model_dump()
        data["system_name"] = data["system_name"].strip()
        data["primary_color"] = data["primary_color"].upper()
        for key in (
            "support_email",
            "support_phone",
            "logo_url",
            "favicon_url",
            "sign_in_bg_url",
            "email_footer",
        ):
            if data.get(key) is not None:
                data[key] = data[key].strip() or None

        existing = await self.repo.get_exact_by_company_code(company_code)
        if existing is not None:
            return await self.repo.update(existing, data)

        data["company_code"] = company_code
        data["create_by"] = create_by
        return await self.repo.create(SystemSetting(**data))

    async def reset_system_setting(
        self, company_code: str | None = None
    ) -> SystemSettingResponse:
        await self.repo.delete_by_company_code(company_code)
        return SystemSettingResponse(company_code=company_code)
