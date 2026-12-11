from uuid import UUID

from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.core.enum import AccountRole, EmployeeStatus
from app.core.security import TokenPayload, get_current_token, require_roles
from app.domain.employee.schema import EmployeeCreateRequest, EmployeeResponse, EmployeeUpdateRequest
from app.modules.organization import get_company_code
from app.repositories.department_repository import DepartmentRepository
from app.repositories.employee_repository import EmployeeRepository
from app.services.employee_service import EmployeeService

router = APIRouter(prefix="/api/v1/employees", tags=["employees"])


def get_employee_service(db: AsyncSession = Depends(get_db)) -> EmployeeService:
    return EmployeeService(EmployeeRepository(db), DepartmentRepository(db))


@router.post("", response_model=EmployeeResponse, status_code=status.HTTP_201_CREATED)
async def create_employee(
    payload: EmployeeCreateRequest,
    token: TokenPayload = Depends(require_roles(AccountRole.ADMIN, AccountRole.SUPER_ADMIN)),
    service: EmployeeService = Depends(get_employee_service),
) -> EmployeeResponse:
    return await service.create_employee(
        payload,
        create_by=token.sub,
        company_code=token.company_code,
    )


@router.get("", response_model=list[EmployeeResponse])
async def list_employees(
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=100, ge=1, le=500),
    department_id: UUID | None = Query(default=None),
    status_filter: EmployeeStatus | None = Query(default=None, alias="status"),
    company_code: str | None = Depends(get_company_code),
    service: EmployeeService = Depends(get_employee_service),
) -> list[EmployeeResponse]:
    return await service.list_employees(
        skip=skip,
        limit=limit,
        department_id=department_id,
        status=status_filter,
        company_code=company_code,
    )


@router.get("/me", response_model=EmployeeResponse)
async def get_my_employee_profile(
    token: TokenPayload = Depends(get_current_token),
    service: EmployeeService = Depends(get_employee_service),
) -> EmployeeResponse:
    return await service.get_by_auth_account(token.sub)


@router.get("/{employee_id}", response_model=EmployeeResponse)
async def get_employee(
    employee_id: UUID,
    _: TokenPayload = Depends(get_current_token),
    service: EmployeeService = Depends(get_employee_service),
) -> EmployeeResponse:
    return await service.get_employee(employee_id)


@router.patch("/{employee_id}", response_model=EmployeeResponse)
async def update_employee(
    employee_id: UUID,
    payload: EmployeeUpdateRequest,
    _: TokenPayload = Depends(require_roles(AccountRole.ADMIN, AccountRole.SUPER_ADMIN)),
    service: EmployeeService = Depends(get_employee_service),
) -> EmployeeResponse:
    return await service.update_employee(employee_id, payload)


@router.delete("/{employee_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_employee(
    employee_id: UUID,
    _: TokenPayload = Depends(require_roles(AccountRole.ADMIN, AccountRole.SUPER_ADMIN)),
    service: EmployeeService = Depends(get_employee_service),
) -> None:
    await service.delete_employee(employee_id)
