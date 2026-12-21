from uuid import UUID

from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.core.response import ApiResponse, success_response
from app.core.security import TokenPayload, require_permission
from app.domain.supplier.schema import (
    SupplierCreateRequest,
    SupplierResponse,
    SupplierTypeCreateRequest,
    SupplierTypeResponse,
    SupplierTypeUpdateRequest,
    SupplierUpdateRequest,
)
from app.modules.organization import get_company_code
from app.repositories.supplier_repository import (
    SupplierRepository,
    SupplierTypeRepository,
)
from app.services.supplier_service import SupplierService, SupplierTypeService

type_router = APIRouter(prefix="/supplier-types", tags=["supplier-types"])
router = APIRouter(prefix="/suppliers", tags=["suppliers"])


def get_supplier_type_service(
    db: AsyncSession = Depends(get_db),
) -> SupplierTypeService:
    return SupplierTypeService(SupplierTypeRepository(db))


def get_supplier_service(db: AsyncSession = Depends(get_db)) -> SupplierService:
    return SupplierService(
        repo=SupplierRepository(db),
        type_repo=SupplierTypeRepository(db),
    )


# ── Supplier Types ─────────────────────────────────────────────────────────────


@type_router.get(
    "",
    response_model=ApiResponse[list[SupplierTypeResponse]],
    dependencies=[Depends(require_permission("supplier.read"))],
)
async def list_supplier_types(
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=100, ge=1, le=500),
    is_active: bool | None = Query(default=None),
    company_code: str | None = Depends(get_company_code),
    service: SupplierTypeService = Depends(get_supplier_type_service),
) -> ApiResponse[list[SupplierTypeResponse]]:
    items = await service.list_supplier_types(
        skip=skip,
        limit=limit,
        is_active=is_active,
        company_code=company_code,
    )
    return success_response(
        data=items,
        message="Supplier types retrieved successfully.",
    )


@type_router.get(
    "/{type_id}",
    response_model=ApiResponse[SupplierTypeResponse],
    dependencies=[Depends(require_permission("supplier.read"))],
)
async def get_supplier_type(
    type_id: UUID,
    service: SupplierTypeService = Depends(get_supplier_type_service),
) -> ApiResponse[SupplierTypeResponse]:
    item = await service.get_supplier_type(type_id)
    return success_response(
        data=item,
        message="Supplier type retrieved successfully.",
    )


@type_router.post(
    "",
    response_model=ApiResponse[SupplierTypeResponse],
    status_code=status.HTTP_201_CREATED,
)
async def create_supplier_type(
    payload: SupplierTypeCreateRequest,
    token: TokenPayload = Depends(require_permission("supplier.create")),
    company_code: str | None = Depends(get_company_code),
    service: SupplierTypeService = Depends(get_supplier_type_service),
) -> ApiResponse[SupplierTypeResponse]:
    item = await service.create_supplier_type(
        payload,
        create_by=token.sub,
        company_code=company_code or token.company_code,
    )
    return success_response(
        data=item,
        message="Supplier type created successfully.",
    )


@type_router.patch(
    "/{type_id}",
    response_model=ApiResponse[SupplierTypeResponse],
    dependencies=[Depends(require_permission("supplier.update"))],
)
async def update_supplier_type(
    type_id: UUID,
    payload: SupplierTypeUpdateRequest,
    service: SupplierTypeService = Depends(get_supplier_type_service),
) -> ApiResponse[SupplierTypeResponse]:
    item = await service.update_supplier_type(type_id, payload)
    return success_response(
        data=item,
        message="Supplier type updated successfully.",
    )


@type_router.delete(
    "/{type_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    dependencies=[Depends(require_permission("supplier.delete"))],
)
async def delete_supplier_type(
    type_id: UUID,
    service: SupplierTypeService = Depends(get_supplier_type_service),
) -> None:
    await service.delete_supplier_type(type_id)


# ── Suppliers ──────────────────────────────────────────────────────────────────


@router.get(
    "",
    response_model=ApiResponse[list[SupplierResponse]],
    dependencies=[Depends(require_permission("supplier.read"))],
)
async def list_suppliers(
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=100, ge=1, le=500),
    supplier_type_id: UUID | None = Query(default=None),
    is_active: bool | None = Query(default=None),
    search: str | None = Query(default=None),
    company_code: str | None = Depends(get_company_code),
    service: SupplierService = Depends(get_supplier_service),
) -> ApiResponse[list[SupplierResponse]]:
    suppliers = await service.list_suppliers(
        skip=skip,
        limit=limit,
        supplier_type_id=supplier_type_id,
        is_active=is_active,
        search=search,
        company_code=company_code,
    )
    return success_response(
        data=suppliers,
        message="Suppliers retrieved successfully.",
    )


@router.get(
    "/{supplier_id}",
    response_model=ApiResponse[SupplierResponse],
    dependencies=[Depends(require_permission("supplier.read"))],
)
async def get_supplier(
    supplier_id: UUID,
    service: SupplierService = Depends(get_supplier_service),
) -> ApiResponse[SupplierResponse]:
    supplier = await service.get_supplier(supplier_id)
    return success_response(
        data=supplier,
        message="Supplier retrieved successfully.",
    )


@router.post(
    "",
    response_model=ApiResponse[SupplierResponse],
    status_code=status.HTTP_201_CREATED,
)
async def create_supplier(
    payload: SupplierCreateRequest,
    token: TokenPayload = Depends(require_permission("supplier.create")),
    company_code: str | None = Depends(get_company_code),
    service: SupplierService = Depends(get_supplier_service),
) -> ApiResponse[SupplierResponse]:
    supplier = await service.create_supplier(
        payload,
        create_by=token.sub,
        company_code=company_code or token.company_code,
    )
    return success_response(
        data=supplier,
        message="Supplier created successfully.",
    )


@router.patch(
    "/{supplier_id}",
    response_model=ApiResponse[SupplierResponse],
    dependencies=[Depends(require_permission("supplier.update"))],
)
async def update_supplier(
    supplier_id: UUID,
    payload: SupplierUpdateRequest,
    service: SupplierService = Depends(get_supplier_service),
) -> ApiResponse[SupplierResponse]:
    supplier = await service.update_supplier(supplier_id, payload)
    return success_response(
        data=supplier,
        message="Supplier updated successfully.",
    )


@router.delete(
    "/{supplier_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    dependencies=[Depends(require_permission("supplier.delete"))],
)
async def delete_supplier(
    supplier_id: UUID,
    service: SupplierService = Depends(get_supplier_service),
) -> None:
    await service.delete_supplier(supplier_id)
