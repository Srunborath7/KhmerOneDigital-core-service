from datetime import datetime, timezone
from uuid import UUID

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.domain.department.model import Department
from app.repositories.base.base_repository import BaseRepository


class DepartmentRepository(BaseRepository[Department]):
    """Repository for Department persistence."""

    def __init__(self, db: AsyncSession) -> None:
        super().__init__(Department, db)

    async def get_active_by_id(self, department_id: UUID) -> Department | None:
        stmt = select(Department).where(Department.id == department_id, Department.deleted_at.is_(None))
        result = await self.db.execute(stmt)
        return result.scalar_one_or_none()

    async def get_by_code(self, code: str) -> Department | None:
        stmt = select(Department).where(Department.code == code, Department.deleted_at.is_(None))
        result = await self.db.execute(stmt)
        return result.scalar_one_or_none()

    async def get_by_name(self, name: str) -> Department | None:
        stmt = select(Department).where(Department.name == name, Department.deleted_at.is_(None))
        result = await self.db.execute(stmt)
        return result.scalar_one_or_none()

    async def list_active(
        self,
        skip: int = 0,
        limit: int = 100,
        is_active: bool | None = None,
        company_code: str | None = None,
    ) -> list[Department]:
        stmt = select(Department).where(Department.deleted_at.is_(None))
        if is_active is not None:
            stmt = stmt.where(Department.is_active.is_(is_active))
        if company_code is not None:
            stmt = stmt.where(Department.company_code == company_code)
        stmt = stmt.order_by(Department.name.asc()).offset(skip).limit(limit)
        result = await self.db.execute(stmt)
        return list(result.scalars().all())

    async def soft_delete(self, department: Department) -> None:
        department.deleted_at = datetime.now(timezone.utc)
        department.is_active = False
        await self.db.commit()

    async def get_next_sequence_code(self, prefix: str = "DEPT-") -> str:
        stmt = (
            select(Department.code)
            .where(Department.code.like(f"{prefix}%"))
            .order_by(Department.code.desc())
            .limit(1)
        )
        result = await self.db.execute(stmt)
        last_code = result.scalar_one_or_none()
        if not last_code:
            return f"{prefix}0001"

        suffix = last_code[len(prefix) :]
        next_num = int(suffix) + 1 if suffix.isdigit() else 1
        return f"{prefix}{next_num:04d}"
