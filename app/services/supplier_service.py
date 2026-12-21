from uuid import UUID

from app.core.exception import BadRequestException, ConflictException, NotFoundException
from app.domain.supplier.model import Supplier, SupplierType
from app.domain.supplier.schema import (
    SupplierCreateRequest,
    SupplierTypeCreateRequest,
    SupplierTypeUpdateRequest,
    SupplierUpdateRequest,
)
from app.repositories.supplier_repository import (
    SupplierRepository,
    SupplierTypeRepository,
)
from app.services.base.base_service import BaseService


class SupplierTypeService(BaseService[SupplierType, SupplierTypeRepository]):
    """Business logic for SupplierType management."""

    def __init__(self, repo: SupplierTypeRepository) -> None:
        super().__init__(repo, entity_name="SupplierType")

    async def get_supplier_type(self, type_id: UUID) -> SupplierType:
        supplier_type = await self.repo.get_active_by_id(type_id)
        if supplier_type is None:
            raise NotFoundException("Supplier type not found.")
        return supplier_type

    async def list_supplier_types(
        self,
        skip: int = 0,
        limit: int = 100,
        is_active: bool | None = None,
        company_code: str | None = None,
    ) -> list[SupplierType]:
        return await self.repo.list_active(
            skip=skip,
            limit=limit,
            is_active=is_active,
            company_code=company_code,
        )

    async def create_supplier_type(
        self,
        payload: SupplierTypeCreateRequest,
        create_by: UUID,
        company_code: str | None = None,
    ) -> SupplierType:
        trimmed_name = payload.name.strip()
        if (
            await self.repo.get_by_name(trimmed_name, company_code=company_code)
            is not None
        ):
            raise ConflictException("Supplier type name already exists.")
        data = payload.model_dump()
        data["name"] = trimmed_name
        data["create_by"] = create_by
        data["company_code"] = company_code
        supplier_type = SupplierType(**data)
        return await self.repo.create(supplier_type)

    async def update_supplier_type(
        self,
        type_id: UUID,
        payload: SupplierTypeUpdateRequest,
    ) -> SupplierType:
        supplier_type = await self.get_supplier_type(type_id)
        data = payload.model_dump(exclude_unset=True)

        if "name" in data and data["name"] is not None:
            trimmed_name = data["name"].strip()
            data["name"] = trimmed_name
            if trimmed_name != supplier_type.name:
                if (
                    await self.repo.get_by_name(
                        trimmed_name, company_code=supplier_type.company_code
                    )
                    is not None
                ):
                    raise ConflictException("Supplier type name already exists.")

        return await self.repo.update(supplier_type, data)

    async def delete_supplier_type(self, type_id: UUID) -> None:
        supplier_type = await self.get_supplier_type(type_id)
        await self.repo.soft_delete(supplier_type)


class SupplierService(BaseService[Supplier, SupplierRepository]):
    """Business logic for Supplier management."""

    def __init__(
        self,
        repo: SupplierRepository,
        type_repo: SupplierTypeRepository | None = None,
    ) -> None:
        super().__init__(repo, entity_name="Supplier")
        self.type_repo = type_repo

    async def _validate_supplier_type(
        self, supplier_type_id: UUID | None
    ) -> None:
        if supplier_type_id is not None and self.type_repo is not None:
            if await self.type_repo.get_active_by_id(supplier_type_id) is None:
                raise BadRequestException("Supplier type not found.")

    async def get_supplier(self, supplier_id: UUID) -> Supplier:
        supplier = await self.repo.get_active_by_id(supplier_id)
        if supplier is None:
            raise NotFoundException("Supplier not found.")
        return supplier

    async def list_suppliers(
        self,
        skip: int = 0,
        limit: int = 100,
        supplier_type_id: UUID | None = None,
        is_active: bool | None = None,
        search: str | None = None,
        company_code: str | None = None,
    ) -> list[Supplier]:
        return await self.repo.list_active(
            skip=skip,
            limit=limit,
            supplier_type_id=supplier_type_id,
            is_active=is_active,
            search=search,
            company_code=company_code,
        )

    async def create_supplier(
        self,
        payload: SupplierCreateRequest,
        create_by: UUID,
        company_code: str | None = None,
    ) -> Supplier:
        await self._validate_supplier_type(payload.supplier_type_id)
        trimmed_name = payload.name.strip()
        if (
            await self.repo.get_by_name(trimmed_name, company_code=company_code)
            is not None
        ):
            raise ConflictException("Supplier name already exists.")

        data = payload.model_dump()
        data["name"] = trimmed_name
        data["create_by"] = create_by
        data["company_code"] = company_code
        supplier = Supplier(**data)
        return await self.repo.create(supplier)

    async def update_supplier(
        self,
        supplier_id: UUID,
        payload: SupplierUpdateRequest,
    ) -> Supplier:
        supplier = await self.get_supplier(supplier_id)
        data = payload.model_dump(exclude_unset=True)

        if "supplier_type_id" in data:
            await self._validate_supplier_type(data["supplier_type_id"])

        if "name" in data and data["name"] is not None:
            trimmed_name = data["name"].strip()
            data["name"] = trimmed_name
            if trimmed_name != supplier.name:
                if (
                    await self.repo.get_by_name(
                        trimmed_name, company_code=supplier.company_code
                    )
                    is not None
                ):
                    raise ConflictException("Supplier name already exists.")

        return await self.repo.update(supplier, data)

    async def delete_supplier(self, supplier_id: UUID) -> None:
        supplier = await self.get_supplier(supplier_id)
        await self.repo.soft_delete(supplier)
