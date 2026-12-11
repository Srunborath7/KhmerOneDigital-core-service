from uuid import UUID

from fastapi import HTTPException, status

from app.domain.department.model import Department
from app.domain.department.schema import DepartmentCreateRequest, DepartmentUpdateRequest
from app.repositories.department_repository import DepartmentRepository
from app.services.base.base_service import BaseService


class DepartmentService(BaseService[Department, DepartmentRepository]):
    """Business logic for Department management."""

    def __init__(self, repo: DepartmentRepository) -> None:
        super().__init__(repo, entity_name="Department")

    async def get_department(self, department_id: UUID) -> Department:
        department = await self.repo.get_active_by_id(department_id)
        if department is None:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Department not found.")
        return department

    async def list_departments(
        self,
        skip: int = 0,
        limit: int = 100,
        is_active: bool | None = None,
        company_code: str | None = None,
    ) -> list[Department]:
        return await self.repo.list_active(
            skip=skip,
            limit=limit,
            is_active=is_active,
            company_code=company_code,
        )

    async def create_department(
        self,
        payload: DepartmentCreateRequest,
        create_by: UUID,
        company_code: str | None = None,
    ) -> Department:
        if await self.repo.get_by_name(payload.name) is not None:
            raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Department name already exists.")

        code = await self.repo.get_next_sequence_code()
        data = payload.model_dump()
        data["code"] = code
        data["create_by"] = create_by
        data["company_code"] = company_code
        department = Department(**data)
        return await self.repo.create(department)

    async def update_department(self, department_id: UUID, payload: DepartmentUpdateRequest) -> Department:
        department = await self.get_department(department_id)
        data = payload.model_dump(exclude_unset=True)

        if "name" in data and data["name"] != department.name:
            if await self.repo.get_by_name(data["name"]) is not None:
                raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Department name already exists.")

        return await self.repo.update(department, data)

    async def delete_department(self, department_id: UUID) -> None:
        department = await self.get_department(department_id)
        await self.repo.soft_delete(department)
