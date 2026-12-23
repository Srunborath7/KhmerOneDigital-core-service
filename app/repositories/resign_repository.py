from datetime import datetime, timezone
from uuid import UUID

from sqlalchemy import or_, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.domain.employee.model import Employee
from app.domain.resign.model import Resign
from app.repositories.base.base_repository import BaseRepository


class ResignRepository(BaseRepository[Resign]):
    """Repository for Resign persistence."""

    def __init__(self, db: AsyncSession) -> None:
        super().__init__(Resign, db)

    async def get_active_by_id(self, resign_id: UUID) -> Resign | None:
        stmt = select(Resign).where(
            Resign.id == resign_id,
            Resign.deleted_at.is_(None),
        )
        result = await self.db.execute(stmt)
        return result.scalar_one_or_none()

    async def list_active(
        self,
        skip: int = 0,
        limit: int = 100,
        employee_id: UUID | None = None,
        resign_type_id: UUID | None = None,
        resign_status_id: UUID | None = None,
        blacklist: bool | None = None,
        search: str | None = None,
        company_code: str | None = None,
    ) -> list[Resign]:
        stmt = select(Resign).where(Resign.deleted_at.is_(None))
        if employee_id is not None:
            stmt = stmt.where(Resign.employee_id == employee_id)
        if resign_type_id is not None:
            stmt = stmt.where(Resign.resign_type_id == resign_type_id)
        if resign_status_id is not None:
            stmt = stmt.where(Resign.resign_status_id == resign_status_id)
        if blacklist is not None:
            stmt = stmt.where(Resign.blacklist.is_(blacklist))
        if company_code is not None:
            stmt = stmt.where(Resign.company_code == company_code)
        if search and search.strip():
            pattern = f"%{search.strip()}%"
            stmt = stmt.join(Employee, Resign.employee_id == Employee.id).where(
                or_(
                    Resign.reason.ilike(pattern),
                    Resign.notes.ilike(pattern),
                    Employee.employee_code.ilike(pattern),
                    Employee.first_name.ilike(pattern),
                    Employee.last_name.ilike(pattern),
                )
            )
        stmt = stmt.order_by(Resign.created_at.desc()).offset(skip).limit(limit)
        result = await self.db.execute(stmt)
        return list(result.scalars().all())

    async def soft_delete(self, resign: Resign) -> None:
        resign.deleted_at = datetime.now(timezone.utc)
        await self.db.commit()
