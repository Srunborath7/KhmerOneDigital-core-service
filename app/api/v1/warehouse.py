from uuid import UUID

from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.core.enum import WarehouseType
from app.core.response import ApiResponse, success_response
from app.core.security import TokenPayload, require_permission
from app.domain.warehouse.schema import (
    WarehouseCreateRequest,
    WarehouseResponse,
    WarehouseUpdateRequest,
)
from app.modules.organization import get_company_code
from app.repositories.warehouse_repository import WarehouseRepository
from app.services.warehouse_service import WarehouseService

router = APIRouter(prefix="/warehouses", tags=["warehouses"])


def get_warehouse_service(db: AsyncSession = Depends(get_db)) -> WarehouseService:
    return WarehouseService(WarehouseRepository(db))


@router.get("", response_model=ApiResponse[list[WarehouseResponse]], dependencies=[Depends(require_permission("warehouse.read"))])
async def list_warehouses(
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=100, ge=1, le=500),
    is_active: bool | None = Query(default=None),
    branch_id: UUID | None = Query(default=None),
    company_id: UUID | None = Query(default=None),
    warehouse_type: WarehouseType | None = Query(default=None),
    company_code: str | None = Depends(get_company_code),
    service: WarehouseService = Depends(get_warehouse_service),
) -> ApiResponse[list[WarehouseResponse]]:
    warehouses = await service.list_warehouses(
        skip=skip,
        limit=limit,
        is_active=is_active,
        branch_id=branch_id,
        company_id=company_id,
        warehouse_type=warehouse_type,
        company_code=company_code,
    )
    return success_response(
        data=warehouses,
        message="Warehouses retrieved successfully.",
    )


@router.get("/{warehouse_id}", response_model=ApiResponse[WarehouseResponse], dependencies=[Depends(require_permission("warehouse.read"))])
async def get_warehouse(
    warehouse_id: UUID,
    service: WarehouseService = Depends(get_warehouse_service),
) -> ApiResponse[WarehouseResponse]:
    warehouse = await service.get_warehouse(warehouse_id)
    return success_response(
        data=warehouse,
        message="Warehouse retrieved successfully.",
    )


@router.post("", response_model=ApiResponse[WarehouseResponse], status_code=status.HTTP_201_CREATED)
async def create_warehouse(
    payload: WarehouseCreateRequest,
    token: TokenPayload = Depends(require_permission("warehouse.create")),
    service: WarehouseService = Depends(get_warehouse_service),
) -> ApiResponse[WarehouseResponse]:
    warehouse = await service.create_warehouse(
        payload,
        create_by=token.sub,
        company_code=token.company_code,
    )
    return success_response(
        data=warehouse,
        message="Warehouse created successfully.",
    )


@router.patch("/{warehouse_id}", response_model=ApiResponse[WarehouseResponse], dependencies=[Depends(require_permission("warehouse.update"))])
async def update_warehouse(
    warehouse_id: UUID,
    payload: WarehouseUpdateRequest,
    service: WarehouseService = Depends(get_warehouse_service),
) -> ApiResponse[WarehouseResponse]:
    warehouse = await service.update_warehouse(warehouse_id, payload)
    return success_response(
        data=warehouse,
        message="Warehouse updated successfully.",
    )


@router.delete("/{warehouse_id}", status_code=status.HTTP_204_NO_CONTENT, dependencies=[Depends(require_permission("warehouse.delete"))])
async def delete_warehouse(
    warehouse_id: UUID,
    service: WarehouseService = Depends(get_warehouse_service),
) -> None:
    await service.delete_warehouse(warehouse_id)
