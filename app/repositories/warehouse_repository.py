from datetime import datetime, timezone
from uuid import UUID

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.enum import WarehouseType
from app.domain.warehouse.model import Warehouse
from app.repositories.base.base_repository import BaseRepository


class WarehouseRepository(BaseRepository[Warehouse]):
    """Repository for Warehouse persistence."""

    def __init__(self, db: AsyncSession) -> None:
        super().__init__(Warehouse, db)

    async def get_active_by_id(self, warehouse_id: UUID) -> Warehouse | None:
        stmt = select(Warehouse).where(Warehouse.id == warehouse_id, Warehouse.deleted_at.is_(None))
        result = await self.db.execute(stmt)
        return result.scalar_one_or_none()

    async def get_by_code(self, code: str) -> Warehouse | None:
        stmt = select(Warehouse).where(Warehouse.code == code, Warehouse.deleted_at.is_(None))
        result = await self.db.execute(stmt)
        return result.scalar_one_or_none()

    async def get_by_name(self, name: str) -> Warehouse | None:
        stmt = select(Warehouse).where(Warehouse.name == name, Warehouse.deleted_at.is_(None))
        result = await self.db.execute(stmt)
        return result.scalar_one_or_none()

    async def list_active(
        self,
        skip: int = 0,
        limit: int = 100,
        is_active: bool | None = None,
        branch_id: UUID | None = None,
        company_id: UUID | None = None,
        warehouse_type: WarehouseType | None = None,
        company_code: str | None = None,
    ) -> list[Warehouse]:
        stmt = select(Warehouse).where(Warehouse.deleted_at.is_(None))
        if is_active is not None:
            stmt = stmt.where(Warehouse.is_active.is_(is_active))
        if branch_id is not None:
            stmt = stmt.where(Warehouse.branch_id == branch_id)
        if company_id is not None:
            stmt = stmt.where(Warehouse.company_id == company_id)
        if warehouse_type is not None:
            stmt = stmt.where(Warehouse.warehouse_type == warehouse_type)
        if company_code is not None:
            stmt = stmt.where(Warehouse.company_code == company_code)
        stmt = stmt.order_by(Warehouse.name.asc()).offset(skip).limit(limit)
        result = await self.db.execute(stmt)
        return list(result.scalars().all())

    async def soft_delete(self, warehouse: Warehouse) -> None:
        warehouse.deleted_at = datetime.now(timezone.utc)
        warehouse.is_active = False
        await self.db.commit()

    async def get_next_sequence_code(self, prefix: str = "WARH-") -> str:
        stmt = (
            select(Warehouse.code)
            .where(Warehouse.code.like(f"{prefix}%"))
            .order_by(Warehouse.code.desc())
            .limit(1)
        )
        result = await self.db.execute(stmt)
        last_code = result.scalar_one_or_none()
        if not last_code:
            return f"{prefix}0001"

        suffix = last_code[len(prefix) :]
        next_num = int(suffix) + 1 if suffix.isdigit() else 1
        return f"{prefix}{next_num:04d}"
