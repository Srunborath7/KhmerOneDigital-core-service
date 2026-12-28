from datetime import datetime, timezone
from uuid import UUID

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.domain.setting.model import (
    EmployeeType,
    ResignStatus,
    ResignType,
    SystemSetting,
)
from app.repositories.base.base_repository import BaseRepository


class ResignTypeRepository(BaseRepository[ResignType]):
    """Repository for ResignType persistence."""

    def __init__(self, db: AsyncSession) -> None:
        super().__init__(ResignType, db)

    async def get_active_by_id(self, type_id: UUID) -> ResignType | None:
        stmt = select(ResignType).where(
            ResignType.id == type_id,
            ResignType.deleted_at.is_(None),
        )
        result = await self.db.execute(stmt)
        return result.scalar_one_or_none()

    async def get_by_name(
        self, name: str, company_code: str | None = None
    ) -> ResignType | None:
        stmt = select(ResignType).where(
            ResignType.name == name,
            ResignType.deleted_at.is_(None),
        )
        if company_code is not None:
            stmt = stmt.where(ResignType.company_code == company_code)
        result = await self.db.execute(stmt)
        return result.scalar_one_or_none()

    async def list_active(
        self,
        skip: int = 0,
        limit: int = 100,
        is_active: bool | None = None,
        company_code: str | None = None,
    ) -> list[ResignType]:
        stmt = select(ResignType).where(ResignType.deleted_at.is_(None))
        if is_active is not None:
            stmt = stmt.where(ResignType.is_active.is_(is_active))
        if company_code is not None:
            stmt = stmt.where(ResignType.company_code == company_code)
        stmt = stmt.order_by(ResignType.name.asc()).offset(skip).limit(limit)
        result = await self.db.execute(stmt)
        return list(result.scalars().all())

    async def soft_delete(self, resign_type: ResignType) -> None:
        resign_type.deleted_at = datetime.now(timezone.utc)
        resign_type.is_active = False
        await self.db.commit()


class ResignStatusRepository(BaseRepository[ResignStatus]):
    """Repository for ResignStatus persistence."""

    def __init__(self, db: AsyncSession) -> None:
        super().__init__(ResignStatus, db)

    async def get_active_by_id(self, status_id: UUID) -> ResignStatus | None:
        stmt = select(ResignStatus).where(
            ResignStatus.id == status_id,
            ResignStatus.deleted_at.is_(None),
        )
        result = await self.db.execute(stmt)
        return result.scalar_one_or_none()

    async def get_by_name(
        self, name: str, company_code: str | None = None
    ) -> ResignStatus | None:
        stmt = select(ResignStatus).where(
            ResignStatus.name == name,
            ResignStatus.deleted_at.is_(None),
        )
        if company_code is not None:
            stmt = stmt.where(ResignStatus.company_code == company_code)
        result = await self.db.execute(stmt)
        return result.scalar_one_or_none()

    async def list_active(
        self,
        skip: int = 0,
        limit: int = 100,
        is_active: bool | None = None,
        company_code: str | None = None,
    ) -> list[ResignStatus]:
        stmt = select(ResignStatus).where(ResignStatus.deleted_at.is_(None))
        if is_active is not None:
            stmt = stmt.where(ResignStatus.is_active.is_(is_active))
        if company_code is not None:
            stmt = stmt.where(ResignStatus.company_code == company_code)
        stmt = stmt.order_by(ResignStatus.name.asc()).offset(skip).limit(limit)
        result = await self.db.execute(stmt)
        return list(result.scalars().all())

    async def soft_delete(self, resign_status: ResignStatus) -> None:
        resign_status.deleted_at = datetime.now(timezone.utc)
        resign_status.is_active = False
        await self.db.commit()


class EmployeeTypeRepository(BaseRepository[EmployeeType]):
    """Repository for EmployeeType persistence."""

    def __init__(self, db: AsyncSession) -> None:
        super().__init__(EmployeeType, db)

    async def get_active_by_id(self, type_id: UUID) -> EmployeeType | None:
        stmt = select(EmployeeType).where(
            EmployeeType.id == type_id,
            EmployeeType.deleted_at.is_(None),
        )
        result = await self.db.execute(stmt)
        return result.scalar_one_or_none()

    async def get_by_name(
        self, name: str, company_code: str | None = None
    ) -> EmployeeType | None:
        stmt = select(EmployeeType).where(
            EmployeeType.name == name,
            EmployeeType.deleted_at.is_(None),
        )
        if company_code is not None:
            stmt = stmt.where(EmployeeType.company_code == company_code)
        result = await self.db.execute(stmt)
        return result.scalar_one_or_none()

    async def list_active(
        self,
        skip: int = 0,
        limit: int = 100,
        is_active: bool | None = None,
        company_code: str | None = None,
    ) -> list[EmployeeType]:
        stmt = select(EmployeeType).where(EmployeeType.deleted_at.is_(None))
        if is_active is not None:
            stmt = stmt.where(EmployeeType.is_active.is_(is_active))
        if company_code is not None:
            stmt = stmt.where(EmployeeType.company_code == company_code)
        stmt = stmt.order_by(EmployeeType.name.asc()).offset(skip).limit(limit)
        result = await self.db.execute(stmt)
        return list(result.scalars().all())

    async def soft_delete(self, employee_type: EmployeeType) -> None:
        employee_type.deleted_at = datetime.now(timezone.utc)
        employee_type.is_active = False
        await self.db.commit()


class SystemSettingRepository(BaseRepository[SystemSetting]):
    """Repository for SystemSetting persistence."""

    def __init__(self, db: AsyncSession) -> None:
        super().__init__(SystemSetting, db)

    async def get_by_company_code(
        self, company_code: str | None
    ) -> SystemSetting | None:
        if company_code is not None:
            stmt = select(SystemSetting).where(
                SystemSetting.company_code == company_code
            )
            result = await self.db.execute(stmt)
            found = result.scalar_one_or_none()
            if found is not None:
                return found
        stmt = select(SystemSetting).where(SystemSetting.company_code.is_(None))
        result = await self.db.execute(stmt)
        return result.scalar_one_or_none()

    async def get_exact_by_company_code(
        self, company_code: str | None
    ) -> SystemSetting | None:
        if company_code is None:
            stmt = select(SystemSetting).where(SystemSetting.company_code.is_(None))
        else:
            stmt = select(SystemSetting).where(
                SystemSetting.company_code == company_code
            )
        result = await self.db.execute(stmt)
        return result.scalar_one_or_none()

    async def delete_by_company_code(self, company_code: str | None) -> None:
        existing = await self.get_exact_by_company_code(company_code)
        if existing is not None:
            await self.db.delete(existing)
            await self.db.commit()
