from datetime import datetime, timezone
from uuid import UUID

from sqlalchemy import or_, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.domain.supplier.model import Supplier, SupplierType
from app.repositories.base.base_repository import BaseRepository


class SupplierTypeRepository(BaseRepository[SupplierType]):
    """Repository for SupplierType persistence."""

    def __init__(self, db: AsyncSession) -> None:
        super().__init__(SupplierType, db)

    async def get_active_by_id(self, type_id: UUID) -> SupplierType | None:
        stmt = select(SupplierType).where(
            SupplierType.id == type_id,
            SupplierType.deleted_at.is_(None),
        )
        result = await self.db.execute(stmt)
        return result.scalar_one_or_none()

    async def get_by_name(
        self, name: str, company_code: str | None = None
    ) -> SupplierType | None:
        stmt = select(SupplierType).where(
            SupplierType.name == name,
            SupplierType.deleted_at.is_(None),
        )
        if company_code is not None:
            stmt = stmt.where(SupplierType.company_code == company_code)
        result = await self.db.execute(stmt)
        return result.scalar_one_or_none()

    async def list_active(
        self,
        skip: int = 0,
        limit: int = 100,
        is_active: bool | None = None,
        company_code: str | None = None,
    ) -> list[SupplierType]:
        stmt = select(SupplierType).where(SupplierType.deleted_at.is_(None))
        if is_active is not None:
            stmt = stmt.where(SupplierType.is_active.is_(is_active))
        if company_code is not None:
            stmt = stmt.where(SupplierType.company_code == company_code)
        stmt = stmt.order_by(SupplierType.name.asc()).offset(skip).limit(limit)
        result = await self.db.execute(stmt)
        return list(result.scalars().all())

    async def soft_delete(self, supplier_type: SupplierType) -> None:
        supplier_type.deleted_at = datetime.now(timezone.utc)
        supplier_type.is_active = False
        await self.db.commit()


class SupplierRepository(BaseRepository[Supplier]):
    """Repository for Supplier persistence."""

    def __init__(self, db: AsyncSession) -> None:
        super().__init__(Supplier, db)

    async def get_active_by_id(self, supplier_id: UUID) -> Supplier | None:
        stmt = select(Supplier).where(
            Supplier.id == supplier_id,
            Supplier.deleted_at.is_(None),
        )
        result = await self.db.execute(stmt)
        return result.scalar_one_or_none()

    async def get_by_name(
        self, name: str, company_code: str | None = None
    ) -> Supplier | None:
        stmt = select(Supplier).where(
            Supplier.name == name,
            Supplier.deleted_at.is_(None),
        )
        if company_code is not None:
            stmt = stmt.where(Supplier.company_code == company_code)
        result = await self.db.execute(stmt)
        return result.scalar_one_or_none()

    async def list_active(
        self,
        skip: int = 0,
        limit: int = 100,
        supplier_type_id: UUID | None = None,
        is_active: bool | None = None,
        search: str | None = None,
        company_code: str | None = None,
    ) -> list[Supplier]:
        stmt = select(Supplier).where(Supplier.deleted_at.is_(None))
        if supplier_type_id is not None:
            stmt = stmt.where(Supplier.supplier_type_id == supplier_type_id)
        if is_active is not None:
            stmt = stmt.where(Supplier.is_active.is_(is_active))
        if company_code is not None:
            stmt = stmt.where(Supplier.company_code == company_code)
        if search and search.strip():
            pattern = f"%{search.strip()}%"
            stmt = stmt.where(
                or_(
                    Supplier.name.ilike(pattern),
                    Supplier.code.ilike(pattern),
                    Supplier.contact_name.ilike(pattern),
                    Supplier.phone.ilike(pattern),
                    Supplier.email.ilike(pattern),
                )
            )
        stmt = stmt.order_by(Supplier.name.asc()).offset(skip).limit(limit)
        result = await self.db.execute(stmt)
        return list(result.scalars().all())

    async def soft_delete(self, supplier: Supplier) -> None:
        supplier.deleted_at = datetime.now(timezone.utc)
        supplier.is_active = False
        await self.db.commit()
