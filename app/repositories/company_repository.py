from datetime import datetime, timezone
from uuid import UUID

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.domain.company.model import Company
from app.repositories.base.base_repository import BaseRepository


class CompanyRepository(BaseRepository[Company]):
    """Repository for Company Profile persistence."""

    def __init__(self, db: AsyncSession) -> None:
        super().__init__(Company, db)

    async def get_active_by_id(self, company_id: UUID) -> Company | None:
        stmt = select(Company).where(Company.id == company_id, Company.deleted_at.is_(None))
        result = await self.db.execute(stmt)
        return result.scalar_one_or_none()

    async def get_active_by_company_code(self, company_code: str) -> Company | None:
        stmt = select(Company).where(
            Company.company_code == company_code,
            Company.deleted_at.is_(None),
        )
        result = await self.db.execute(stmt)
        return result.scalar_one_or_none()

    async def get_by_code(self, code: str) -> Company | None:
        stmt = select(Company).where(Company.code == code, Company.deleted_at.is_(None))
        result = await self.db.execute(stmt)
        return result.scalar_one_or_none()

    async def get_by_name(self, name: str) -> Company | None:
        stmt = select(Company).where(Company.name == name, Company.deleted_at.is_(None))
        result = await self.db.execute(stmt)
        return result.scalar_one_or_none()

    async def list_active(
        self,
        skip: int = 0,
        limit: int = 100,
        is_active: bool | None = None,
        company_code: str | None = None,
    ) -> list[Company]:
        stmt = select(Company).where(Company.deleted_at.is_(None))
        if is_active is not None:
            stmt = stmt.where(Company.is_active.is_(is_active))
        if company_code is not None:
            stmt = stmt.where(Company.company_code == company_code)
        stmt = stmt.order_by(Company.name.asc()).offset(skip).limit(limit)
        result = await self.db.execute(stmt)
        return list(result.scalars().all())

    async def soft_delete(self, company: Company) -> None:
        company.deleted_at = datetime.now(timezone.utc)
        company.is_active = False
        await self.db.commit()

    async def get_next_sequence_code(self, prefix: str = "COMP-") -> str:
        stmt = (
            select(Company.code)
            .where(Company.code.like(f"{prefix}%"))
            .order_by(Company.code.desc())
            .limit(1)
        )
        result = await self.db.execute(stmt)
        last_code = result.scalar_one_or_none()
        if not last_code:
            return f"{prefix}0001"

        suffix = last_code[len(prefix) :]
        next_num = int(suffix) + 1 if suffix.isdigit() else 1
        return f"{prefix}{next_num:04d}"