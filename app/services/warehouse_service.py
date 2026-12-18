from uuid import UUID

from app.core.enum import WarehouseType
from app.core.exception import ConflictException, NotFoundException
from app.domain.warehouse.model import Warehouse
from app.domain.warehouse.schema import WarehouseCreateRequest, WarehouseUpdateRequest
from app.repositories.warehouse_repository import WarehouseRepository
from app.services.base.base_service import BaseService


class WarehouseService(BaseService[Warehouse, WarehouseRepository]):
    """Business logic for Warehouse management."""

    def __init__(self, repo: WarehouseRepository) -> None:
        super().__init__(repo, entity_name="Warehouse")

    async def get_warehouse(self, warehouse_id: UUID) -> Warehouse:
        warehouse = await self.repo.get_active_by_id(warehouse_id)
        if warehouse is None:
            raise NotFoundException("Warehouse not found.")
        return warehouse

    async def list_warehouses(
        self,
        skip: int = 0,
        limit: int = 100,
        is_active: bool | None = None,
        branch_id: UUID | None = None,
        company_id: UUID | None = None,
        warehouse_type: WarehouseType | None = None,
        company_code: str | None = None,
    ) -> list[Warehouse]:
        return await self.repo.list_active(
            skip=skip,
            limit=limit,
            is_active=is_active,
            branch_id=branch_id,
            company_id=company_id,
            warehouse_type=warehouse_type,
            company_code=company_code,
        )

    async def create_warehouse(
        self,
        payload: WarehouseCreateRequest,
        create_by: UUID,
        company_code: str | None = None,
    ) -> Warehouse:
        if await self.repo.get_by_name(payload.name) is not None:
            raise ConflictException("Warehouse name already exists.")

        data = payload.model_dump()
        data["code"] = await self.repo.get_next_sequence_code()
        data["create_by"] = create_by
        data["company_code"] = company_code
        warehouse = Warehouse(**data)
        return await self.repo.create(warehouse)

    async def update_warehouse(
        self,
        warehouse_id: UUID,
        payload: WarehouseUpdateRequest,
    ) -> Warehouse:
        warehouse = await self.get_warehouse(warehouse_id)
        data = payload.model_dump(exclude_unset=True)

        if "name" in data and data["name"] != warehouse.name:
            if await self.repo.get_by_name(data["name"]) is not None:
                raise ConflictException("Warehouse name already exists.")

        return await self.repo.update(warehouse, data)

    async def delete_warehouse(self, warehouse_id: UUID) -> None:
        warehouse = await self.get_warehouse(warehouse_id)
        await self.repo.soft_delete(warehouse)
