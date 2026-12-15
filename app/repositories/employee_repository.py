from datetime import datetime, timezone
from uuid import UUID

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.enum import EmployeeStatus
from app.domain.employee.model import Employee, EmployeeType
from app.repositories.base.base_repository import BaseRepository


class EmployeeRepository(BaseRepository[Employee]):
    """Repository for Employee persistence."""

    def __init__(self, db: AsyncSession) -> None:
        super().__init__(Employee, db)

    async def get_active_by_id(self, employee_id: UUID) -> Employee | None:
        stmt = select(Employee).where(Employee.id == employee_id, Employee.deleted_at.is_(None))
        result = await self.db.execute(stmt)
        return result.scalar_one_or_none()

    async def get_by_code(self, employee_code: str) -> Employee | None:
        stmt = select(Employee).where(Employee.employee_code == employee_code, Employee.deleted_at.is_(None))
        result = await self.db.execute(stmt)
        return result.scalar_one_or_none()

    async def get_by_email(self, email: str) -> Employee | None:
        stmt = select(Employee).where(Employee.email == email.strip().lower(), Employee.deleted_at.is_(None))
        result = await self.db.execute(stmt)
        return result.scalar_one_or_none()

    async def get_by_phone(self, phone_number: str) -> Employee | None:
        stmt = select(Employee).where(Employee.phone_number == phone_number, Employee.deleted_at.is_(None))
        result = await self.db.execute(stmt)
        return result.scalar_one_or_none()

    async def get_by_auth_account_id(self, auth_account_id: UUID) -> Employee | None:
        stmt = select(Employee).where(Employee.auth_account_id == auth_account_id, Employee.deleted_at.is_(None))
        result = await self.db.execute(stmt)
        return result.scalar_one_or_none()

    async def list_active(
        self,
        skip: int = 0,
        limit: int = 100,
        department_id: UUID | None = None,
        status: EmployeeStatus | None = None,
        company_code: str | None = None,
    ) -> list[Employee]:
        stmt = select(Employee).where(Employee.deleted_at.is_(None))
        if department_id is not None:
            stmt = stmt.where(Employee.department_id == department_id)
        if status is not None:
            stmt = stmt.where(Employee.status == status)
        if company_code is not None:
            stmt = stmt.where(Employee.company_code == company_code)
        stmt = stmt.order_by(Employee.created_at.desc()).offset(skip).limit(limit)
        result = await self.db.execute(stmt)
        return list(result.scalars().all())

    async def soft_delete(self, employee: Employee) -> None:
        employee.deleted_at = datetime.now(timezone.utc)
        employee.is_active = False
        await self.db.commit()

    async def get_next_sequence_code(self, prefix: str = "EMP-") -> str:
        stmt = (
            select(Employee.employee_code)
            .where(Employee.employee_code.like(f"{prefix}%"))
            .order_by(Employee.employee_code.desc())
            .limit(1)
        )
        result = await self.db.execute(stmt)
        last_code = result.scalar_one_or_none()
        if not last_code:
            return f"{prefix}0001"

        suffix = last_code[len(prefix) :]
        next_num = int(suffix) + 1 if suffix.isdigit() else 1
        return f"{prefix}{next_num:04d}"


class EmployeeTypeRepository(BaseRepository[EmployeeType]):
    """Repository for EmployeeType persistence."""

    def __init__(self, db: AsyncSession) -> None:
        super().__init__(EmployeeType, db)

    async def get_active_by_id(self, employee_type_id: UUID) -> EmployeeType | None:
        stmt = select(EmployeeType).where(
            EmployeeType.id == employee_type_id,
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
