from uuid import UUID

from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.core.response import ApiResponse, success_response
from app.core.security import TokenPayload, require_permission
from app.domain.setting.schema import (
    EmployeeTypeCreateRequest,
    EmployeeTypeResponse,
    EmployeeTypeUpdateRequest,
    ResignStatusCreateRequest,
    ResignStatusResponse,
    ResignStatusUpdateRequest,
    ResignTypeCreateRequest,
    ResignTypeResponse,
    ResignTypeUpdateRequest,
    SystemSettingResponse,
    SystemSettingUpsertRequest,
)
from app.modules.organization import get_company_code
from app.repositories.setting_repository import (
    EmployeeTypeRepository,
    ResignStatusRepository,
    ResignTypeRepository,
    SystemSettingRepository,
)
from app.services.setting_service import (
    EmployeeTypeService,
    ResignStatusService,
    ResignTypeService,
    SystemSettingService,
)

router = APIRouter(prefix="/settings", tags=["settings"])


def get_system_setting_service(
    db: AsyncSession = Depends(get_db),
) -> SystemSettingService:
    return SystemSettingService(SystemSettingRepository(db))


def get_resign_type_service(
    db: AsyncSession = Depends(get_db),
) -> ResignTypeService:
    return ResignTypeService(ResignTypeRepository(db))


def get_resign_status_service(
    db: AsyncSession = Depends(get_db),
) -> ResignStatusService:
    return ResignStatusService(ResignStatusRepository(db))


def get_employee_type_service(
    db: AsyncSession = Depends(get_db),
) -> EmployeeTypeService:
    return EmployeeTypeService(EmployeeTypeRepository(db))


#Resign Types 

@router.get("/resign-types", response_model=ApiResponse[list[ResignTypeResponse]], dependencies=[Depends(require_permission("setting.read"))])
async def list_resign_types(
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=100, ge=1, le=500),
    is_active: bool | None = Query(default=None),
    company_code: str | None = Depends(get_company_code),
    service: ResignTypeService = Depends(get_resign_type_service),
) -> ApiResponse[list[ResignTypeResponse]]:
    items = await service.list_resign_types(
        skip=skip,
        limit=limit,
        is_active=is_active,
        company_code=company_code,
    )
    return success_response(data=items, message="Resign types retrieved successfully.")


@router.get("/resign-types/{type_id}", response_model=ApiResponse[ResignTypeResponse], dependencies=[Depends(require_permission("setting.read"))])
async def get_resign_type(
    type_id: UUID,
    service: ResignTypeService = Depends(get_resign_type_service),
) -> ApiResponse[ResignTypeResponse]:
    item = await service.get_resign_type(type_id)
    return success_response(data=item, message="Resign type retrieved successfully.")

@router.post("/resign-types", response_model=ApiResponse[ResignTypeResponse], status_code=status.HTTP_201_CREATED)
async def create_resign_type(
    payload: ResignTypeCreateRequest,
    token: TokenPayload = Depends(require_permission("setting.create")),
    company_code: str | None = Depends(get_company_code),
    service: ResignTypeService = Depends(get_resign_type_service),
) -> ApiResponse[ResignTypeResponse]:
    item = await service.create_resign_type(
        payload,
        create_by=token.sub,
        company_code=company_code or token.company_code,
    )
    return success_response(data=item, message="Resign type created successfully.")


@router.patch("/resign-types/{type_id}", response_model=ApiResponse[ResignTypeResponse], dependencies=[Depends(require_permission("setting.update"))])
async def update_resign_type(
    type_id: UUID,
    payload: ResignTypeUpdateRequest,
    service: ResignTypeService = Depends(get_resign_type_service),
) -> ApiResponse[ResignTypeResponse]:
    item = await service.update_resign_type(type_id, payload)
    return success_response(data=item, message="Resign type updated successfully.")


@router.delete("/resign-types/{type_id}", status_code=status.HTTP_204_NO_CONTENT, dependencies=[Depends(require_permission("setting.delete"))])
async def delete_resign_type(
    type_id: UUID,
    service: ResignTypeService = Depends(get_resign_type_service),
) -> None:
    await service.delete_resign_type(type_id)


#Resign Statuses
@router.get("/resign-statuses", response_model=ApiResponse[list[ResignStatusResponse]], dependencies=[Depends(require_permission("setting.read"))])
async def list_resign_statuses(
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=100, ge=1, le=500),
    is_active: bool | None = Query(default=None),
    company_code: str | None = Depends(get_company_code),
    service: ResignStatusService = Depends(get_resign_status_service),
) -> ApiResponse[list[ResignStatusResponse]]:
    items = await service.list_resign_statuses(
        skip=skip,
        limit=limit,
        is_active=is_active,
        company_code=company_code,
    )
    return success_response(data=items, message="Resign statuses retrieved successfully.")


@router.get("/resign-statuses/{status_id}", response_model=ApiResponse[ResignStatusResponse], dependencies=[Depends(require_permission("setting.read"))])
async def get_resign_status(
    status_id: UUID,
    service: ResignStatusService = Depends(get_resign_status_service),
) -> ApiResponse[ResignStatusResponse]:
    item = await service.get_resign_status(status_id)
    return success_response(data=item, message="Resign status retrieved successfully.")


@router.post("/resign-statuses", response_model=ApiResponse[ResignStatusResponse], status_code=status.HTTP_201_CREATED)
async def create_resign_status(
    payload: ResignStatusCreateRequest,
    token: TokenPayload = Depends(require_permission("setting.create")),
    company_code: str | None = Depends(get_company_code),
    service: ResignStatusService = Depends(get_resign_status_service),
) -> ApiResponse[ResignStatusResponse]:
    item = await service.create_resign_status(
        payload,
        create_by=token.sub,
        company_code=company_code or token.company_code,
    )
    return success_response(data=item, message="Resign status created successfully.")


@router.patch("/resign-statuses/{status_id}", response_model=ApiResponse[ResignStatusResponse], dependencies=[Depends(require_permission("setting.update"))])
async def update_resign_status(
    status_id: UUID,
    payload: ResignStatusUpdateRequest,
    service: ResignStatusService = Depends(get_resign_status_service),
) -> ApiResponse[ResignStatusResponse]:
    item = await service.update_resign_status(status_id, payload)
    return success_response(data=item, message="Resign status updated successfully.")


@router.delete("/resign-statuses/{status_id}", status_code=status.HTTP_204_NO_CONTENT, dependencies=[Depends(require_permission("setting.delete"))])
async def delete_resign_status(
    status_id: UUID,
    service: ResignStatusService = Depends(get_resign_status_service),
) -> None:
    await service.delete_resign_status(status_id)


#Employee Types
@router.get("/employee-types", response_model=ApiResponse[list[EmployeeTypeResponse]], dependencies=[Depends(require_permission("setting.read"))])
async def list_employee_types(
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=100, ge=1, le=500),
    is_active: bool | None = Query(default=None),
    company_code: str | None = Depends(get_company_code),
    service: EmployeeTypeService = Depends(get_employee_type_service),
) -> ApiResponse[list[EmployeeTypeResponse]]:
    items = await service.list_employee_types(
        skip=skip,
        limit=limit,
        is_active=is_active,
        company_code=company_code,
    )
    return success_response(data=items, message="Employee types retrieved successfully.")


@router.get("/employee-types/{type_id}", response_model=ApiResponse[EmployeeTypeResponse], dependencies=[Depends(require_permission("setting.read"))])
async def get_employee_type(
    type_id: UUID,
    service: EmployeeTypeService = Depends(get_employee_type_service),
) -> ApiResponse[EmployeeTypeResponse]:
    item = await service.get_employee_type(type_id)
    return success_response(data=item, message="Employee type retrieved successfully.")


@router.post("/employee-types", response_model=ApiResponse[EmployeeTypeResponse], status_code=status.HTTP_201_CREATED)
async def create_employee_type(
    payload: EmployeeTypeCreateRequest,
    token: TokenPayload = Depends(require_permission("setting.create")),
    company_code: str | None = Depends(get_company_code),
    service: EmployeeTypeService = Depends(get_employee_type_service),
) -> ApiResponse[EmployeeTypeResponse]:
    item = await service.create_employee_type(
        payload,
        create_by=token.sub,
        company_code=company_code or token.company_code,
    )
    return success_response(data=item, message="Employee type created successfully.")


@router.patch("/employee-types/{type_id}", response_model=ApiResponse[EmployeeTypeResponse], dependencies=[Depends(require_permission("setting.update"))])
async def update_employee_type(
    type_id: UUID,
    payload: EmployeeTypeUpdateRequest,
    service: EmployeeTypeService = Depends(get_employee_type_service),
) -> ApiResponse[EmployeeTypeResponse]:
    item = await service.update_employee_type(type_id, payload)
    return success_response(data=item, message="Employee type updated successfully.")


@router.delete("/employee-types/{type_id}", status_code=status.HTTP_204_NO_CONTENT, dependencies=[Depends(require_permission("setting.delete"))])
async def delete_employee_type(
    type_id: UUID,
    service: EmployeeTypeService = Depends(get_employee_type_service),
) -> None:
    await service.delete_employee_type(type_id)


# ── System & Branding Settings ─────────────────────────────────────────────────


@router.get(
    "/system",
    response_model=ApiResponse[SystemSettingResponse],
)
async def get_system_setting(
    company_code: str | None = Depends(get_company_code),
    service: SystemSettingService = Depends(get_system_setting_service),
) -> ApiResponse[SystemSettingResponse]:
    item = await service.get_system_setting(company_code=company_code)
    return success_response(
        data=item,
        message="System settings retrieved successfully.",
    )


@router.put(
    "/system",
    response_model=ApiResponse[SystemSettingResponse],
)
async def upsert_system_setting(
    payload: SystemSettingUpsertRequest,
    token: TokenPayload = Depends(require_permission("setting.update")),
    company_code: str | None = Depends(get_company_code),
    service: SystemSettingService = Depends(get_system_setting_service),
) -> ApiResponse[SystemSettingResponse]:
    item = await service.upsert_system_setting(
        payload,
        create_by=token.sub,
        company_code=company_code or token.company_code,
    )
    return success_response(
        data=item,
        message="System settings saved successfully.",
    )


@router.post(
    "/system/reset",
    response_model=ApiResponse[SystemSettingResponse],
)
async def reset_system_setting(
    token: TokenPayload = Depends(require_permission("setting.update")),
    company_code: str | None = Depends(get_company_code),
    service: SystemSettingService = Depends(get_system_setting_service),
) -> ApiResponse[SystemSettingResponse]:
    item = await service.reset_system_setting(
        company_code=company_code or token.company_code,
    )
    return success_response(
        data=item,
        message="System settings reset to default.",
    )
