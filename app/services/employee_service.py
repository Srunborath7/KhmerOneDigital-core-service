from uuid import UUID

from app.core.enum import EmployeeStatus
from app.core.exception import ConflictException, NotFoundException
from app.domain.employee.model import Employee, EmployeeType
from app.domain.employee.schema import (
    EmployeeCreateRequest,
    EmployeeTypeCreateRequest,
    EmployeeTypeUpdateRequest,
    EmployeeUpdateRequest,
)
from app.repositories.department_repository import DepartmentRepository
from app.repositories.employee_repository import (
    EmployeeRepository,
    EmployeeTypeRepository,
)
from app.repositories.position_repository import PositionRepository
from app.services.base.base_service import BaseService


class EmployeeService(BaseService[Employee, EmployeeRepository]):
    """Business logic for Employee management."""

    def __init__(
        self,
        repo: EmployeeRepository,
        department_repo: DepartmentRepository | None = None,
        position_repo: PositionRepository | None = None,
        employee_type_repo: EmployeeTypeRepository | None = None,
    ) -> None:
        super().__init__(repo, entity_name="Employee")
        self.department_repo = department_repo
        self.position_repo = position_repo
        self.employee_type_repo = employee_type_repo

    async def get_employee(self, employee_id: UUID) -> Employee:
        employee = await self.repo.get_active_by_id(employee_id)
        if employee is None:
            raise NotFoundException("Employee not found.")
        return employee

    async def get_by_auth_account(self, auth_account_id: UUID) -> Employee:
        employee = await self.repo.get_by_auth_account_id(auth_account_id)
        if employee is None:
            raise NotFoundException("Employee profile not found.")
        return employee

    async def list_employees(
        self,
        skip: int = 0,
        limit: int = 100,
        department_id: UUID | None = None,
        status: EmployeeStatus | None = None,
        company_code: str | None = None,
    ) -> list[Employee]:
        return await self.repo.list_active(
            skip=skip,
            limit=limit,
            department_id=department_id,
            status=status,
            company_code=company_code,
        )

    async def create_employee(
        self,
        payload: EmployeeCreateRequest,
        create_by: UUID,
        company_code: str | None = None,
    ) -> Employee:
        normalized_email = payload.email.strip().lower()
        if await self.repo.get_by_email(normalized_email) is not None:
            raise ConflictException("Email is already registered.")
        if payload.phone_number and await self.repo.get_by_phone(payload.phone_number) is not None:
            raise ConflictException("Phone number is already registered.")
        if payload.auth_account_id and await self.repo.get_by_auth_account_id(payload.auth_account_id) is not None:
            raise ConflictException("Auth account is already linked to another employee.")
        if payload.department_id and self.department_repo is not None:
            if await self.department_repo.get_active_by_id(payload.department_id) is None:
                raise NotFoundException("Department not found.")

        data = payload.model_dump()
        if payload.position_id and self.position_repo is not None:
            pos = await self.position_repo.get_active_by_id(payload.position_id)
            if pos is None:
                raise NotFoundException("Position not found.")
            if not data.get("position"):
                data["position"] = pos.name
        if payload.employee_type_id and self.employee_type_repo is not None:
            if await self.employee_type_repo.get_active_by_id(payload.employee_type_id) is None:
                raise NotFoundException("Employee type not found.")
        data["email"] = normalized_email
        data["employee_code"] = await self.repo.get_next_sequence_code()
        data["create_by"] = create_by
        data["company_code"] = company_code
        employee = Employee(**data)
        return await self.repo.create(employee)

    async def update_employee(self, employee_id: UUID, payload: EmployeeUpdateRequest) -> Employee:
        employee = await self.get_employee(employee_id)
        data = payload.model_dump(exclude_unset=True)

        if "email" in data and data["email"] is not None:
            data["email"] = data["email"].strip().lower()
            if data["email"] != employee.email and await self.repo.get_by_email(data["email"]) is not None:
                raise ConflictException("Email is already registered.")

        if "phone_number" in data and data["phone_number"] and data["phone_number"] != employee.phone_number:
            if await self.repo.get_by_phone(data["phone_number"]) is not None:
                raise ConflictException("Phone number is already registered.")

        if (
            "auth_account_id" in data
            and data["auth_account_id"] is not None
            and data["auth_account_id"] != employee.auth_account_id
        ):
            if await self.repo.get_by_auth_account_id(data["auth_account_id"]) is not None:
                raise ConflictException("Auth account is already linked to another employee.")

        if (
            "department_id" in data
            and data["department_id"] is not None
            and self.department_repo is not None
        ):
            if await self.department_repo.get_active_by_id(data["department_id"]) is None:
                raise NotFoundException("Department not found.")

        if (
            "position_id" in data
            and data["position_id"] is not None
            and self.position_repo is not None
        ):
            pos = await self.position_repo.get_active_by_id(data["position_id"])
            if pos is None:
                raise NotFoundException("Position not found.")
            if "position" not in data or data["position"] is None:
                data["position"] = pos.name

        if (
            "employee_type_id" in data
            and data["employee_type_id"] is not None
            and self.employee_type_repo is not None
        ):
            if await self.employee_type_repo.get_active_by_id(data["employee_type_id"]) is None:
                raise NotFoundException("Employee type not found.")

        return await self.repo.update(employee, data)

    async def delete_employee(self, employee_id: UUID) -> None:
        employee = await self.get_employee(employee_id)
        await self.repo.soft_delete(employee)


class EmployeeTypeService(BaseService[EmployeeType, EmployeeTypeRepository]):
    """Business logic for EmployeeType management."""

    def __init__(self, repo: EmployeeTypeRepository) -> None:
        super().__init__(repo, entity_name="EmployeeType")

    async def get_employee_type(self, employee_type_id: UUID) -> EmployeeType:
        employee_type = await self.repo.get_active_by_id(employee_type_id)
        if employee_type is None:
            raise NotFoundException("Employee type not found.")
        return employee_type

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
        if await self.repo.get_by_name(payload.name, company_code=company_code) is not None:
            raise ConflictException("Employee type name already exists.")
        data = payload.model_dump()
        data["create_by"] = create_by
        data["company_code"] = company_code
        employee_type = EmployeeType(**data)
        return await self.repo.create(employee_type)

    async def update_employee_type(
        self, employee_type_id: UUID, payload: EmployeeTypeUpdateRequest
    ) -> EmployeeType:
        employee_type = await self.get_employee_type(employee_type_id)
        data = payload.model_dump(exclude_unset=True)

        if "name" in data and data["name"] is not None and data["name"] != employee_type.name:
            if (
                await self.repo.get_by_name(data["name"], company_code=employee_type.company_code)
                is not None
            ):
                raise ConflictException("Employee type name already exists.")
        return await self.repo.update(employee_type, data)

    async def delete_employee_type(self, employee_type_id: UUID) -> None:
        employee_type = await self.get_employee_type(employee_type_id)
        await self.repo.soft_delete(employee_type)
