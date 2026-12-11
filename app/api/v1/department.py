from uuid import UUID

from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.core.enum import AccountRole
from app.core.response import ApiResponse, success_response
from app.core.security import TokenPayload, get_current_token, require_roles
from app.domain.department.schema import (
    DepartmentCreateRequest,
    DepartmentResponse,
    DepartmentUpdateRequest,
)
from app.modules.organization import get_company_code
from app.repositories.department_repository import DepartmentRepository
from app.services.department_service import DepartmentService

router = APIRouter(prefix="/departments", tags=["departments"])


def get_department_service(db: AsyncSession = Depends(get_db)) -> DepartmentService:
    return DepartmentService(DepartmentRepository(db))


@router.post("", response_model=ApiResponse[DepartmentResponse], status_code=status.HTTP_201_CREATED)
async def create_department(
    payload: DepartmentCreateRequest,
    token: TokenPayload = Depends(require_roles(AccountRole.ADMIN, AccountRole.SUPER_ADMIN)),
    service: DepartmentService = Depends(get_department_service),
) -> ApiResponse[DepartmentResponse]:
    department = await service.create_department(
        payload,
        create_by=token.sub,
        company_code=token.company_code,
    )
    return success_response(data=department, message="Department created successfully.")


@router.get("", response_model=ApiResponse[list[DepartmentResponse]])
async def list_departments(
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=100, ge=1, le=500),
    is_active: bool | None = Query(default=None),
    company_code: str | None = Depends(get_company_code),
    service: DepartmentService = Depends(get_department_service),
) -> ApiResponse[list[DepartmentResponse]]:
    departments = await service.list_departments(
        skip=skip,
        limit=limit,
        is_active=is_active,
        company_code=company_code,
    )
    return success_response(data=departments, message="Departments retrieved successfully.")


@router.get("/{department_id}", response_model=ApiResponse[DepartmentResponse])
async def get_department(
    department_id: UUID,
    _: TokenPayload = Depends(get_current_token),
    service: DepartmentService = Depends(get_department_service),
) -> ApiResponse[DepartmentResponse]:
    department = await service.get_department(department_id)
    return success_response(data=department, message="Department retrieved successfully.")


@router.patch("/{department_id}", response_model=ApiResponse[DepartmentResponse])
async def update_department(
    department_id: UUID,
    payload: DepartmentUpdateRequest,
    _: TokenPayload = Depends(require_roles(AccountRole.ADMIN, AccountRole.SUPER_ADMIN)),
    service: DepartmentService = Depends(get_department_service),
) -> ApiResponse[DepartmentResponse]:
    department = await service.update_department(department_id, payload)
    return success_response(data=department, message="Department updated successfully.")


@router.delete("/{department_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_department(
    department_id: UUID,
    _: TokenPayload = Depends(require_roles(AccountRole.ADMIN, AccountRole.SUPER_ADMIN)),
    service: DepartmentService = Depends(get_department_service),
) -> None:
    await service.delete_department(department_id)
