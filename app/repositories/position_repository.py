from datetime import datetime, timezone
from uuid import UUID

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from app.repositories.base.base_repository import BaseRepository
from app.domain.position.model import Position


class PositionRepository(BaseRepository[Position]):
    """Repository for Position persistence."""

    def __init__(self, db: AsyncSession) -> None:
        super().__init__(Position, db)

    async def get_active_by_id(self, position_id: UUID) -> Position | None:
        stmt = select(Position).where(Position.id == position_id, Position.deleted_at.is_(None))
        result = await self.db.execute(stmt)
        return result.scalar_one_or_none()

    async def get_by_name(
        self, name: str, company_code: str | None = None
    ) -> Position | None:
        stmt = select(Position).where(Position.name == name, Position.deleted_at.is_(None))
        if company_code is not None:
            stmt = stmt.where(Position.company_code == company_code)
        result = await self.db.execute(stmt)
        return result.scalar_one_or_none()

    async def list_active(
        self,
        skip: int = 0,
        limit: int = 100,
        is_active: bool | None = None,
        company_code: str | None = None,
    ) -> list[Position]:
        stmt = select(Position).where(Position.deleted_at.is_(None))
        if is_active is not None:
            stmt = stmt.where(Position.is_active.is_(is_active))
        if company_code is not None:
            stmt = stmt.where(Position.company_code == company_code)
        stmt = stmt.order_by(Position.name.asc()).offset(skip).limit(limit)
        result = await self.db.execute(stmt)
        return list(result.scalars().all())

    async def soft_delete(self, company: Position) -> None:
        company.deleted_at = datetime.now(timezone.utc)
        company.is_active = False
        await self.db.commit()
    