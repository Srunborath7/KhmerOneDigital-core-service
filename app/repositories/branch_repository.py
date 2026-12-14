from datetime import datetime, timezone
from uuid import UUID

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.domain.branch.model import Branch
from app.repositories.base.base_repository import BaseRepository


class BranchRepository(BaseRepository[Branch]):
    """Repository for Branch persistence."""

    def __init__(self, db: AsyncSession) -> None:
        super().__init__(Branch, db)

    async def get_active_by_id(self, branch_id: UUID) -> Branch | None:
        stmt = select(Branch).where(Branch.id == branch_id, Branch.deleted_at.is_(None))
        result = await self.db.execute(stmt)
        return result.scalar_one_or_none()

    async def get_by_code(self, code: str) -> Branch | None:
        stmt = select(Branch).where(Branch.code == code, Branch.deleted_at.is_(None))
        result = await self.db.execute(stmt)
        return result.scalar_one_or_none()

    async def get_by_name(self, name: str) -> Branch | None:
        stmt = select(Branch).where(Branch.name == name, Branch.deleted_at.is_(None))
        result = await self.db.execute(stmt)
        return result.scalar_one_or_none()

    async def list_active(
        self,
        skip: int = 0,
        limit: int = 100,
        is_active: bool | None = None,
        company_code: str | None = None,
    ) -> list[Branch]:
        stmt = select(Branch).where(Branch.deleted_at.is_(None))
        if is_active is not None:
            stmt = stmt.where(Branch.is_active.is_(is_active))
        if company_code is not None:
            stmt = stmt.where(Branch.company_code == company_code)
        stmt = stmt.order_by(Branch.name.asc()).offset(skip).limit(limit)
        result = await self.db.execute(stmt)
        return list(result.scalars().all())

    async def soft_delete(self, company: Branch) -> None:
        company.deleted_at = datetime.now(timezone.utc)
        company.is_active = False
        await self.db.commit()

    async def get_next_sequence_code(self, prefix: str = "COMP-") -> str:
        stmt = (
            select(Branch.code)
            .where(Branch.code.like(f"{prefix}%"))
            .order_by(Branch.code.desc())
            .limit(1)
        )
        result = await self.db.execute(stmt)
        last_code = result.scalar_one_or_none()
        if not last_code:
            return f"{prefix}0001"
    
        suffix = last_code[len(prefix) :]
        next_num = int(suffix) + 1 if suffix.isdigit() else 1
        return f"{prefix}{next_num:04d}"
    
    