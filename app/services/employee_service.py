from uuid import UUID

from fastapi import HTTPException, status

from app.core.enum import EmployeeStatus
from app.domain.employee.model import Employee
from app.domain.employee.schema import EmployeeCreateRequest, EmployeeUpdateRequest
from app.repositories.department_repository import DepartmentRepository
from app.repositories.employee_repository import EmployeeRepository
from app.services.base.base_service import BaseService


class EmployeeService(BaseService[Employee, EmployeeRepository]):
    """Business logic for Employee management."""

    def __init__(self, repo: EmployeeRepository, department_repo: DepartmentRepository | None = None) -> None:
        super().__init__(repo, entity_name="Employee")
        self.department_repo = department_repo

    async def get_employee(self, employee_id: UUID) -> Employee:
        employee = await self.repo.get_active_by_id(employee_id)
        if employee is None:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Employee not found.")
        return employee

    async def get_by_auth_account(self, auth_account_id: UUID) -> Employee:
        employee = await self.repo.get_by_auth_account_id(auth_account_id)
        if employee is None:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Employee profile not found.")
        return employee

    async def list_employees(
        self,
        skip: int = 0,
        limit: int = 100,
        department_id: UUID | None = None,
        department: str | None = None,
        status: EmployeeStatus | None = None,
    ) -> list[Employee]:
        return await self.repo.list_active(
            skip=skip,
            limit=limit,
            department_id=department_id,
            department=department,
            status=status,
        )

    async def create_employee(self, payload: EmployeeCreateRequest) -> Employee:
        normalized_email = payload.email.strip().lower()
        if await self.repo.get_by_code(payload.employee_code) is not None:
            raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Employee code already exists.")
        if await self.repo.get_by_email(normalized_email) is not None:
            raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Email is already registered.")
        if payload.phone_number and await self.repo.get_by_phone(payload.phone_number) is not None:
            raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Phone number is already registered.")
        if payload.auth_account_id and await self.repo.get_by_auth_account_id(payload.auth_account_id) is not None:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Auth account is already linked to another employee.",
            )
        if payload.department_id and self.department_repo is not None:
            if await self.department_repo.get_active_by_id(payload.department_id) is None:
                raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Department not found.")

        data = payload.model_dump()
        data["email"] = normalized_email
        employee = Employee(**data)
        return await self.repo.create(employee)

    async def update_employee(self, employee_id: UUID, payload: EmployeeUpdateRequest) -> Employee:
        employee = await self.get_employee(employee_id)
        data = payload.model_dump(exclude_unset=True)

        if "employee_code" in data and data["employee_code"] != employee.employee_code:
            if await self.repo.get_by_code(data["employee_code"]) is not None:
                raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Employee code already exists.")

        if "email" in data and data["email"] is not None:
            data["email"] = data["email"].strip().lower()
            if data["email"] != employee.email and await self.repo.get_by_email(data["email"]) is not None:
                raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Email is already registered.")

        if "phone_number" in data and data["phone_number"] and data["phone_number"] != employee.phone_number:
            if await self.repo.get_by_phone(data["phone_number"]) is not None:
                raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Phone number is already registered.")

        if (
            "auth_account_id" in data
            and data["auth_account_id"] is not None
            and data["auth_account_id"] != employee.auth_account_id
        ):
            if await self.repo.get_by_auth_account_id(data["auth_account_id"]) is not None:
                raise HTTPException(
                    status_code=status.HTTP_409_CONFLICT,
                    detail="Auth account is already linked to another employee.",
                )

        if (
            "department_id" in data
            and data["department_id"] is not None
            and self.department_repo is not None
        ):
            if await self.department_repo.get_active_by_id(data["department_id"]) is None:
                raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Department not found.")

        return await self.repo.update(employee, data)

    async def delete_employee(self, employee_id: UUID) -> None:
        employee = await self.get_employee(employee_id)
        await self.repo.soft_delete(employee)
