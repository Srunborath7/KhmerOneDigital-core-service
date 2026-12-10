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
    ) -> list[Department]:
        return await self.repo.list_active(skip=skip, limit=limit, is_active=is_active)

    async def create_department(self, payload: DepartmentCreateRequest) -> Department:
        if await self.repo.get_by_code(payload.code) is not None:
            raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Department code already exists.")
        if await self.repo.get_by_name(payload.name) is not None:
            raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Department name already exists.")

        department = Department(**payload.model_dump())
        return await self.repo.create(department)

    async def update_department(self, department_id: UUID, payload: DepartmentUpdateRequest) -> Department:
        department = await self.get_department(department_id)
        data = payload.model_dump(exclude_unset=True)

        if "code" in data and data["code"] != department.code:
            if await self.repo.get_by_code(data["code"]) is not None:
                raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Department code already exists.")

        if "name" in data and data["name"] != department.name:
            if await self.repo.get_by_name(data["name"]) is not None:
                raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Department name already exists.")

        return await self.repo.update(department, data)

    async def delete_department(self, department_id: UUID) -> None:
        department = await self.get_department(department_id)
        await self.repo.soft_delete(department)
