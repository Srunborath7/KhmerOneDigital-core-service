from uuid import UUID

from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.core.enum import EmployeeStatus
from app.core.response import ApiResponse, success_response
from app.core.security import TokenPayload, get_current_token, require_permission
from app.domain.employee.schema import EmployeeCreateRequest, EmployeeResponse, EmployeeUpdateRequest
from app.modules.organization import get_company_code
from app.repositories.department_repository import DepartmentRepository
from app.repositories.employee_repository import EmployeeRepository
from app.repositories.position_repository import PositionRepository
from app.repositories.setting_repository import EmployeeTypeRepository
from app.services.employee_service import EmployeeService

router = APIRouter(prefix="/employees", tags=["employees"])


def get_employee_service(db: AsyncSession = Depends(get_db)) -> EmployeeService:
    return EmployeeService(
        EmployeeRepository(db),
        DepartmentRepository(db),
        PositionRepository(db),
        EmployeeTypeRepository(db),
    )


@router.post("", response_model=ApiResponse[EmployeeResponse], status_code=status.HTTP_201_CREATED)
async def create_employee(
    payload: EmployeeCreateRequest,
    token: TokenPayload = Depends(require_permission("employee.create")),
    service: EmployeeService = Depends(get_employee_service),
) -> ApiResponse[EmployeeResponse]:
    employee = await service.create_employee(
        payload,
        create_by=token.sub,
        company_code=token.company_code,
    )
    return success_response(data=employee, message="Employee created successfully.")


@router.get("", response_model=ApiResponse[list[EmployeeResponse]], dependencies=[Depends(require_permission("employee.read"))])
async def list_employees(
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=100, ge=1, le=500),
    department_id: UUID | None = Query(default=None),
    status_filter: EmployeeStatus | None = Query(default=None, alias="status"),
    company_code: str | None = Depends(get_company_code),
    service: EmployeeService = Depends(get_employee_service),
) -> ApiResponse[list[EmployeeResponse]]:
    employees = await service.list_employees(
        skip=skip,
        limit=limit,
        department_id=department_id,
        status=status_filter,
        company_code=company_code,
    )
    return success_response(data=employees, message="Employees retrieved successfully.")


@router.get("/me", response_model=ApiResponse[EmployeeResponse])
async def get_my_employee_profile(
    token: TokenPayload = Depends(get_current_token),
    service: EmployeeService = Depends(get_employee_service),
) -> ApiResponse[EmployeeResponse]:
    employee = await service.get_by_auth_account(token.sub)
    return success_response(data=employee, message="Employee profile retrieved successfully.")


@router.get("/{employee_id}", response_model=ApiResponse[EmployeeResponse], dependencies=[Depends(require_permission("employee.read"))])
async def get_employee(
    employee_id: UUID,
    service: EmployeeService = Depends(get_employee_service),
) -> ApiResponse[EmployeeResponse]:
    employee = await service.get_employee(employee_id)
    return success_response(data=employee, message="Employee retrieved successfully.")


@router.patch("/{employee_id}", response_model=ApiResponse[EmployeeResponse], dependencies=[Depends(require_permission("employee.update"))])
async def update_employee(
    employee_id: UUID,
    payload: EmployeeUpdateRequest,
    service: EmployeeService = Depends(get_employee_service),
) -> ApiResponse[EmployeeResponse]:
    employee = await service.update_employee(employee_id, payload)
    return success_response(data=employee, message="Employee updated successfully.")


@router.delete("/{employee_id}", status_code=status.HTTP_204_NO_CONTENT, dependencies=[Depends(require_permission("employee.delete"))])
async def delete_employee(
    employee_id: UUID,
    service: EmployeeService = Depends(get_employee_service),
) -> None:
    await service.delete_employee(employee_id)
